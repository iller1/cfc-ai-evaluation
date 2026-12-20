"""Information Passport CP-15 candidate: explicit policy copy/reconstruction guard.

The CP-01 reference module is copied byte-for-byte for its tested receipt schema,
Ed25519 signing and strict parser. CP-08 retains CP-01 through CP-07 reference source byte-for-byte.
Trusted control-plane/clock/channel assumptions remain synthetic and explicit.
"""
from __future__ import annotations

import base64
import hmac
import binascii
import secrets
import threading
import weakref
from dataclasses import dataclass, field, replace

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
from passport_cp01_reference import (
    IDENTIFIER, Receipt, VerifyContext, TrustedKey, claims_for, digest,
    issue, _signed_bytes, STATUS_ESTABLISHED, STATUS_REJECTED, STATUS_UNRESOLVED,
)

USE_NOT_REQUESTED = 'USE_NOT_REQUESTED'
USE_AUTHORIZED = 'USE_AUTHORIZED'
USE_REJECTED = 'USE_REJECTED'
USE_BLOCKED = 'USE_BLOCKED'


def _id(name: str, value: str) -> None:
    if type(value) is not str or not IDENTIFIER.fullmatch(value):
        raise ValueError('INVALID_' + name.upper())


@dataclass(frozen=True)
class RequestSpec:
    """Registered by a TRUSTED control plane; never inferred from an agent receipt."""
    request_id: str
    nonce: str
    source_id: str
    issuer_id: str
    record_id: str
    record_version: str
    scope: str
    audience: str
    initiator_id: str
    issued_at: int
    valid_until: int

    def __post_init__(self):
        for k in ('request_id', 'nonce', 'source_id', 'issuer_id', 'record_id', 'record_version',
                  'scope', 'audience', 'initiator_id'):
            _id(k, getattr(self, k))
        if type(self.issued_at) is not int or type(self.valid_until) is not int or self.issued_at < 0 or self.valid_until <= self.issued_at:
            raise ValueError('INVALID_REQUEST_WINDOW')


class GrantError(Exception):
    """Expected authorization/issuance failure with a stable code."""


@dataclass
class _Grant:
    spec: RequestSpec
    state: str = 'active'


@dataclass(frozen=True)
class SourceEnrollment:
    """Opaque local capability issued only by a trusted control-plane operation.

    Fields are descriptive, not self-authenticating; PolicyState checks exact object
    identity against its own enrollment registry. No production identity provider.
    """
    enrollment_id: str
    source_id: str
    issuer_id: str
    key_id: str


class RequestAuthority:
    """In-memory one-shot request registry. grant/revoke are trusted control-plane APIs.

    The random handle is a bearer capability, not a production authentication scheme.
    The protected issue method is called exclusively by the controlled mock source.
    """
    def __new__(cls, *args, **kwargs):
        instance = super().__new__(cls)
        # Protect the *object* as well as the policy: a.__init__(another_unbound_policy)
        # must not rebind a canonical authority to two policy instances.
        instance._construction_lock = threading.RLock()
        return instance

    def __init__(self, policy: PolicyState):
        if not isinstance(policy, PolicyState):
            raise TypeError('POLICY_REQUIRED')
        # The object-level lock prevents concurrent explicit __init__ calls against
        # different policies from both winning separate policy-level locks.
        with self._construction_lock:
            if '_policy' in vars(self):
                raise GrantError('POLICY_AUTHORITY_ALREADY_BOUND')
            # Reject before writing any registry field; publish only when complete.
            with policy._lock:
                if policy._request_authority is not None:
                    raise GrantError('POLICY_AUTHORITY_ALREADY_BOUND')
                self._policy = policy
                self._lock = policy._lock
                self._by_handle: dict[str, _Grant] = {}
                self._request_ids: set[str] = set()
                self._nonces: set[tuple[str, str]] = set()
                self._issued_by_receipt: dict[str, tuple] = {}
                self._issued_by_event: dict[tuple[str, str], str] = {}
                # CP-08: callback mutation guard. Protected by the shared policy RLock.
                self._builder_active = False
                self._builder_violation = False
                policy._request_authority = self

    def _assert_canonical_locked(self) -> None:
        if self._policy._request_authority is not self:
            raise GrantError('NON_CANONICAL_REQUEST_AUTHORITY')

    def _reject_builder_mutation_locked(self) -> None:
        # A caught exception must still taint the outer issuance attempt.
        if self._builder_active:
            self._builder_violation = True
            raise GrantError('BUILDER_TRUSTED_STATE_MUTATION_FORBIDDEN')

    def grant(self, spec: RequestSpec) -> str:
        with self._lock:
            self._reject_builder_mutation_locked()
            if not isinstance(spec, RequestSpec):
                raise TypeError('TRUSTED_REQUEST_SPEC_REQUIRED')
            self._assert_canonical_locked()
            if spec.request_id in self._request_ids or (spec.source_id, spec.nonce) in self._nonces:
                raise GrantError('DUPLICATE_REQUEST_OR_NONCE')
            handle = secrets.token_urlsafe(32)
            while handle in self._by_handle:
                handle = secrets.token_urlsafe(32)
            self._by_handle[handle] = _Grant(spec)
            self._request_ids.add(spec.request_id)
            self._nonces.add((spec.source_id, spec.nonce))
            return handle

    def revoke(self, request_id: str) -> None:
        """Trusted control-plane action; never carried in the untrusted receipt."""
        with self._lock:
            self._reject_builder_mutation_locked()
            self._assert_canonical_locked()
            for grant in self._by_handle.values():
                if grant.spec.request_id == request_id:
                    if grant.state == 'used':
                        raise GrantError('REQUEST_ALREADY_USED_USE_RECEIPT_REVOCATION')
                    grant.state = 'revoked'
                    return
            raise GrantError('UNKNOWN_REQUEST')

    def _issue_once(self, handle: str, source_id: str, issuer_id: str, now: int, builder):
        # CP-09: invocation is forbidden while a builder is active, even if
        # malformed arguments would otherwise trigger an early validation error.
        # Keep the same lock through validation and the pre-existing issuance flow.
        with self._lock:
            self._reject_builder_mutation_locked()
            if type(handle) is not str:
                raise GrantError('INVALID_REQUEST_HANDLE')
            if type(now) is not int or now < 0:
                raise GrantError('INVALID_TIME')
            self._assert_canonical_locked()
            grant = self._by_handle.get(handle)
            if grant is None:
                raise GrantError('UNKNOWN_REQUEST_HANDLE')
            if grant.state == 'revoked':
                raise GrantError('REQUEST_REVOKED')
            if grant.state == 'used':
                raise GrantError('REQUEST_ALREADY_USED')
            spec = grant.spec
            if spec.source_id != source_id or spec.issuer_id != issuer_id:
                raise GrantError('REQUEST_SOURCE_MISMATCH')
            if not spec.issued_at <= now < spec.valid_until:
                raise GrantError('REQUEST_NOT_CURRENT')
            # Only the mock source may perform builder(). Issuance and grant consumption
            # serialize under the authority lock. Failure does not consume the grant.
            # The callback may read trusted state but must not call any trusted
            # mutation API. Nested calls through the shared RLock are rejected;
            # caught rejections still invalidate the enclosing issuance.
            original_epoch = self._policy._epoch
            self._builder_violation = False
            self._builder_active = True
            try:
                result = builder(spec)
            finally:
                self._builder_active = False
            if self._builder_violation:
                raise GrantError('BUILDER_TRUSTED_STATE_MUTATION_FORBIDDEN')
            if self._policy._epoch != original_epoch or grant.state != 'active':
                raise GrantError('BUILDER_TRUSTED_STATE_CHANGED')
            if type(result) is not tuple or len(result) != 2 or not isinstance(result[1], Receipt):
                raise GrantError('INVALID_ISSUANCE_RESULT')
            content, receipt = result
            # CP-07: reject a malformed trusted-builder payload with a stable
            # contract code BEFORE digest/content binding. No grant, receipt
            # registry, use journal, or policy epoch mutation has happened yet.
            # Deliberately use exact bytes, matching the existing source/digest
            # contract: str, bytearray, memoryview and bytes subclasses are not
            # accepted as issued record bytes.
            if type(content) is not bytes:
                raise GrantError('ISSUANCE_INVALID_CONTENT_TYPE')
            claims = receipt.claims
            # Independently bind the entire authorization-bearing subset of the
            # signed receipt to RequestSpec. The trusted builder's declaration is
            # NOT accepted as its own authorization to widen scope or lifetime.
            claim_fields = ('source_id', 'issuer_id', 'request_id', 'nonce', 'record_id',
                            'record_version', 'content_hash', 'retrieval_event_id',
                            'scope', 'audience', 'issued_at', 'valid_until')
            expected_fields = {
                'source_id': spec.source_id, 'issuer_id': spec.issuer_id,
                'request_id': spec.request_id, 'nonce': spec.nonce,
                'record_id': spec.record_id, 'record_version': spec.record_version,
                'content_hash': digest(content), 'scope': spec.scope,
                'audience': spec.audience, 'issued_at': now,
            }
            if claims['event_kind'] != 'retrieval' or any(
                claims[name] != value for name, value in expected_fields.items()
            ):
                raise GrantError('ISSUANCE_BINDING_MISMATCH')
            # A receipt may expire earlier than its grant but never later. Reject
            # both an already expired receipt and a misissued future timestamp.
            if not now < claims['valid_until'] <= spec.valid_until:
                raise GrantError('ISSUANCE_TIME_WINDOW_MISMATCH')
            # CP-10: a signed claim cannot silently give a second byte sequence
            # the same record version. A missing source binding cannot be supplied
            # by the builder's own receipt. All lookups are from trusted policy.
            source_version = (spec.source_id, spec.record_id, spec.record_version)
            recorded_digest = self._policy._record_versions.get(source_version)
            if recorded_digest is None:
                raise GrantError('ISSUANCE_SOURCE_VERSION_NOT_REGISTERED')
            if recorded_digest != digest(content):
                raise GrantError('ISSUANCE_SOURCE_VERSION_CONTENT_CONFLICT')
            # CP-11: a raw digest pin alone is not proof that its *first* write
            # passed trusted enrollment. This index is committed with the pin.
            enrollment_id = self._policy._record_registration.get(source_version)
            enrollment = self._policy._enrollments.get(enrollment_id)
            if enrollment is None or enrollment.source_id != spec.source_id:
                raise GrantError('ISSUANCE_SOURCE_VERSION_REGISTRATION_UNVERIFIED')
            # CP-06: issuance precommit cryptographic and trust-policy verification.
            # Do not consume the grant or populate either issuance index for an
            # unverifiable, ineligible or wrongly attributed receipt. This reads
            # the trusted PolicyState key registry, not any issuer self-attestation.
            trust_key = self._policy._keys.get((claims['issuer_id'], claims['key_id']))
            if trust_key is None:
                raise GrantError('ISSUANCE_UNKNOWN_SIGNER')
            if trust_key.status == 'unknown':
                raise GrantError('ISSUANCE_KEY_STATUS_UNKNOWN')
            if trust_key.status == 'revoked':
                raise GrantError('ISSUANCE_KEY_REVOKED')
            if not trust_key.valid_from <= now < trust_key.valid_until:
                raise GrantError('ISSUANCE_KEY_NOT_VALID_AT_ISSUE_TIME')
            if trust_key.source_id != spec.source_id or trust_key.issuer_id != spec.issuer_id:
                raise GrantError('ISSUANCE_ISSUER_SOURCE_BINDING_MISMATCH')
            if 'retrieval' not in trust_key.allowed_kinds:
                raise GrantError('ISSUANCE_OPERATION_NOT_AUTHORIZED')
            try:
                trust_key.public_key.verify(
                    base64.b64decode(receipt.signature, validate=True), _signed_bytes(claims)
                )
            except (InvalidSignature, ValueError, binascii.Error):
                raise GrantError('ISSUANCE_SIGNATURE_INVALID') from None
            except (AttributeError, TypeError):
                raise GrantError('ISSUANCE_KEY_MATERIAL_INVALID') from None
            bound = tuple(claims[name] for name in claim_fields)
            # The authoritative uniqueness domain matches the one-shot use journal:
            # (issuer_id, retrieval_event_id), shared across ALL source instances
            # using this authority. No source-object-local counters are trusted.
            event_key = (claims['issuer_id'], claims['retrieval_event_id'])
            if event_key in self._issued_by_event:
                raise GrantError('DUPLICATE_RETRIEVAL_EVENT_ID')
            if receipt.receipt_id in self._issued_by_receipt:
                raise GrantError('DUPLICATE_RECEIPT_ID')
            # Do not silently turn any pre-existing status (including revoked or
            # unknown) into active. Its mere presence is a precommit conflict.
            if receipt.receipt_id in self._policy._receipt_status:
                raise GrantError('ISSUANCE_PREEXISTING_RECEIPT_STATUS')
            # Register issuance, receipt status and grant consumption atomically.
            # The builder must be free of trusted-policy mutations: a collision
            # must not leave an active but unregistered orphan receipt.
            self._issued_by_receipt[receipt.receipt_id] = bound
            self._issued_by_event[event_key] = receipt.receipt_id
            self._policy._receipt_status[receipt.receipt_id] = 'active'
            self._policy._epoch += 1
            grant.state = 'used'
            return result

    def _check_issued_locked(self, receipt: Receipt):
        """Gate holds the shared trusted-state lock. No agent-supplied issuance metadata."""
        self._assert_canonical_locked()
        actual = self._issued_by_receipt.get(receipt.receipt_id)
        if actual is None:
            return 'NO_AUTHORIZED_ISSUANCE_RECORD'
        c = receipt.claims
        expected = tuple(c[name] for name in ('source_id', 'issuer_id', 'request_id', 'nonce',
                         'record_id', 'record_version', 'content_hash', 'retrieval_event_id',
                         'scope', 'audience', 'issued_at', 'valid_until'))
        if actual != expected:
            return 'ISSUANCE_RECORD_MISMATCH'
        event_key = (c['issuer_id'], c['retrieval_event_id'])
        if self._issued_by_event.get(event_key) != receipt.receipt_id:
            return 'ISSUANCE_EVENT_INDEX_MISMATCH'
        return None


class PolicyState:
    """CP-13: once-only local policy lifecycle; no cross-process guarantees.

    A class-level RLock serializes explicit __init__ calls, including those on a
    bare object created by __new__. Unlike an instance-level bootstrap lock it
    leaves vars(fresh)=={} after CP-12's rejected initial configuration.
    Ordinary same-process code with private-attribute access remains trusted.
    """
    _bootstrap_lock = threading.RLock()
    # CP-14: exact object-identity reservations for live policy instances.
    # Built-in object() cannot be weak-referenced; retain weak owner references
    # and strong capability references, pruning dead owners under bootstrap lock.
    # This is a same-interpreter control-plane mechanism, not administrator auth.
    _admin_bindings = []

    # CP-15: standard-library clone and reconstruction paths must not create
    # a second policy that bypasses the live administrative capability index.
    # The guard is deliberately per-instance, not a class-level monkey patch.
    # It does not provide isolation against trusted same-process code using
    # arbitrary __new__, vars(), or direct private-field assignment.
    def __copy__(self):
        raise GrantError('POLICY_COPY_FORBIDDEN')

    def __deepcopy__(self, memo):
        raise GrantError('POLICY_COPY_FORBIDDEN')

    def __reduce_ex__(self, protocol):
        raise GrantError('POLICY_SERIALIZATION_FORBIDDEN')

    def __reduce__(self):
        raise GrantError('POLICY_SERIALIZATION_FORBIDDEN')

    def __getstate__(self):
        raise GrantError('POLICY_SERIALIZATION_FORBIDDEN')

    def __init__(self, *, enrollment_admin: object = None):
        # Preserve CP-12's fail-before-publication validation and its historic
        # error codes for invalid configurations, including explicit retries.
        if enrollment_admin is None:
            raise TypeError('ENROLLMENT_ADMIN_REQUIRED')
        if type(enrollment_admin) is not object:
            raise TypeError('ENROLLMENT_ADMIN_CAPABILITY_INVALID')
        with PolicyState._bootstrap_lock:
            # Reject if ANY prior instance state exists (including a partial
            # state). Check BEFORE touching the old capability, RLock, epoch,
            # registries or canonical authority; repeated init cannot reset it.
            if vars(self):
                raise GrantError('POLICY_ALREADY_INITIALIZED')
            live_bindings = [(ref, cap) for ref, cap in PolicyState._admin_bindings
                             if ref() is not None]
            if any(cap is enrollment_admin for _, cap in live_bindings):
                raise GrantError('ENROLLMENT_ADMIN_ALREADY_BOUND')
            # Preflight weak-reference support before any state publication.
            owner_ref = weakref.ref(self)
            initial = {
                '_enrollment_admin': enrollment_admin,
                '_lock': threading.RLock(),
                '_keys': {},
                '_receipt_status': {},
                '_epoch': 0,
                '_used_receipts': set(),
                '_used_requests': set(),
                '_used_events': set(),
                '_use_ids': set(),
                '_record_versions': {},
                '_enrollments': {},
                '_record_registration': {},
                '_request_authority': None,
                '_policy_initialized': True,
            }
            # Publish the new policy state as one built-in dict update; no user
            # callbacks occur between its individual field assignments.
            vars(self).update(initial)
            PolicyState._admin_bindings = live_bindings + [(owner_ref, enrollment_admin)]

    def _forbid_builder_mutation_locked(self) -> None:
        authority = self._request_authority
        if authority is not None:
            authority._reject_builder_mutation_locked()

    def add_key(self, entry: TrustedKey) -> None:
        with self._lock:
            self._forbid_builder_mutation_locked()
            if not isinstance(entry, TrustedKey) or entry.valid_until <= entry.valid_from or entry.status not in ('active', 'revoked', 'unknown'):
                raise ValueError('INVALID_TRUST_KEY')
            pair = (entry.issuer_id, entry.key_id)
            if pair in self._keys:
                raise ValueError('DUPLICATE_TRUST_KEY')
            self._keys[pair] = entry
            self._epoch += 1

    def enroll_source(self, issuer_id: str, key_id: str, *, now: int, admin: object) -> SourceEnrollment:
        """TRUSTED CONTROL PLANE ONLY: derive source ID from the existing key.

        Passing a source_id supplied by a prospective source is deliberately not
        supported. This in-process operation DOES NOT authenticate an external
        human or process invoking it; a real control plane must provide that.
        """
        with self._lock:
            self._forbid_builder_mutation_locked()
            if admin is not self._enrollment_admin:
                raise GrantError('SOURCE_ENROLLMENT_NOT_AUTHORIZED')
            _id('issuer_id', issuer_id)
            _id('key_id', key_id)
            if type(now) is not int or now < 0:
                raise GrantError('INVALID_ENROLLMENT_TIME')
            key = self._keys.get((issuer_id, key_id))
            if key is None:
                raise GrantError('ENROLLMENT_UNKNOWN_SIGNER')
            if key.status != 'active':
                raise GrantError('ENROLLMENT_KEY_NOT_ACTIVE')
            if not key.valid_from <= now < key.valid_until:
                raise GrantError('ENROLLMENT_KEY_NOT_CURRENT')
            if 'retrieval' not in key.allowed_kinds:
                raise GrantError('ENROLLMENT_OPERATION_NOT_AUTHORIZED')
            _id('source_id', key.source_id)
            if not isinstance(key.public_key, Ed25519PublicKey):
                raise GrantError('ENROLLMENT_KEY_MATERIAL_INVALID')
            enrollment_id = secrets.token_urlsafe(32)
            while enrollment_id in self._enrollments:
                enrollment_id = secrets.token_urlsafe(32)
            enrolled = SourceEnrollment(enrollment_id, key.source_id, issuer_id, key_id)
            self._enrollments[enrollment_id] = enrolled
            self._epoch += 1
            return enrolled

    def _check_enrollment_locked(self, enrollment: SourceEnrollment, now: int) -> TrustedKey:
        if not isinstance(enrollment, SourceEnrollment) or (self._enrollments.get(enrollment.enrollment_id) is not enrollment):
            raise GrantError('SOURCE_ENROLLMENT_UNRECOGNIZED')
        if type(now) is not int or now < 0:
            raise GrantError('INVALID_ENROLLMENT_TIME')
        key = self._keys.get((enrollment.issuer_id, enrollment.key_id))
        if key is None or key.source_id != enrollment.source_id:
            raise GrantError('SOURCE_ENROLLMENT_KEY_BINDING_MISMATCH')
        if key.status != 'active':
            raise GrantError('SOURCE_ENROLLMENT_KEY_NOT_ACTIVE')
        if not key.valid_from <= now < key.valid_until:
            raise GrantError('SOURCE_ENROLLMENT_KEY_NOT_CURRENT')
        if 'retrieval' not in key.allowed_kinds:
            raise GrantError('SOURCE_ENROLLMENT_OPERATION_NOT_AUTHORIZED')
        return key

    def set_key_status(self, issuer_id: str, key_id: str, status: str) -> None:
        with self._lock:
            self._forbid_builder_mutation_locked()
            if status not in ('active', 'revoked', 'unknown'):
                raise ValueError('INVALID_KEY_STATUS')
            pair = (issuer_id, key_id)
            if pair not in self._keys:
                raise KeyError('UNKNOWN_KEY')
            self._keys[pair] = replace(self._keys[pair], status=status)
            self._epoch += 1

    def set_receipt_status(self, receipt: Receipt, status: str) -> None:
        with self._lock:
            self._forbid_builder_mutation_locked()
            if not isinstance(receipt, Receipt) or status not in ('active', 'revoked', 'unknown'):
                raise ValueError('INVALID_RECEIPT_STATUS')
            self._receipt_status[receipt.receipt_id] = status
            self._epoch += 1

    def inspect_consumed(self, receipt_id: str) -> bool:
        with self._lock:
            return receipt_id in self._used_receipts


class AuthorizedSource:
    """A controlled mock: receipt only issued after an authorized read from its own storage.

    The trusted harness holds request handles. There is no external identity provider,
    no production signing-key storage and no third-party system integration.
    """
    def __init__(self, source_id, issuer_id, key_id, private_key, authority: RequestAuthority,
                 policy: PolicyState, *, enrollment: SourceEnrollment, now: int):
        for name, value in (('source_id', source_id), ('issuer_id', issuer_id), ('key_id', key_id)):
            _id(name, value)
        if not isinstance(policy, PolicyState) or not isinstance(authority, RequestAuthority) or authority._policy is not policy:
            raise TypeError('MATCHING_TRUSTED_POLICY_AND_AUTHORITY_REQUIRED')
        with policy._lock:
            policy._forbid_builder_mutation_locked()
            authority._assert_canonical_locked()
            enrolled_key = policy._check_enrollment_locked(enrollment, now)
            if (source_id, issuer_id, key_id) != (enrollment.source_id, enrollment.issuer_id, enrollment.key_id):
                raise GrantError('SOURCE_ENROLLMENT_IDENTITY_MISMATCH')
            if not isinstance(private_key, Ed25519PrivateKey):
                raise GrantError('SOURCE_PRIVATE_KEY_INVALID')
            actual = private_key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)
            expected = enrolled_key.public_key.public_bytes(Encoding.Raw, PublicFormat.Raw)
            if not hmac.compare_digest(actual, expected):
                raise GrantError('SOURCE_SIGNER_KEY_MISMATCH')
        self.source_id, self.issuer_id, self.key_id = source_id, issuer_id, key_id
        self._enrollment = enrollment
        self._key, self._authority, self._policy = private_key, authority, policy
        self._records: dict[str, tuple[str, bytes]] = {}
        self._lock = threading.RLock()

    def put(self, record_id: str, version: str, content: bytes, *, now: int):
        # Same lock order as issuance: trusted PolicyState, then source storage.
        # A forbidden call by the builder taints issuance before validation.
        with self._policy._lock:
            self._policy._forbid_builder_mutation_locked()
            key = self._policy._check_enrollment_locked(self._enrollment, now)
            if not isinstance(self._key, Ed25519PrivateKey) or not hmac.compare_digest(
                self._key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw),
                key.public_key.public_bytes(Encoding.Raw, PublicFormat.Raw)):
                raise GrantError('SOURCE_SIGNER_KEY_MISMATCH')
            _id('record_id', record_id)
            _id('record_version', version)
            if type(content) is not bytes:
                raise TypeError('CONTENT_MUST_BE_BYTES')
            binding = (self.source_id, record_id, version)
            proposed = digest(content)
            with self._lock:
                current = self._policy._record_versions.get(binding)
                registered = self._policy._record_registration.get(binding)
                if current is not None and current != proposed:
                    raise GrantError('RECORD_VERSION_CONTENT_CONFLICT')
                if current is not None and (registered is None or registered not in self._policy._enrollments):
                    raise GrantError('RECORD_VERSION_REGISTRATION_UNVERIFIED')
                if current is None and registered is not None:
                    raise GrantError('RECORD_VERSION_REGISTRATION_INCONSISTENT')
                # Exact-byte repeats can reselect an earlier version. New pins
                # commit digest + enrollment lineage together, under the lock.
                self._records[record_id] = (version, content)
                if current is None:
                    self._policy._record_versions[binding] = proposed
                    self._policy._record_registration[binding] = self._enrollment.enrollment_id
                    self._policy._epoch += 1

    def read_authorized(self, handle: str, *, now: int, ttl: int = 60):
        if type(ttl) is not int or ttl <= 0:
            raise ValueError('INVALID_TTL')

        def builder(spec):
            # Only an enrolled source may perform the controlled mock read.
            self._policy._check_enrollment_locked(self._enrollment, now)
            with self._lock:
                if spec.record_id not in self._records:
                    raise GrantError('RECORD_NOT_FOUND')
                version, stored = self._records[spec.record_id]
                if version != spec.record_version:
                    raise GrantError('RECORD_VERSION_MISMATCH')
                registered = self._policy._record_versions.get(
                    (spec.source_id, spec.record_id, spec.record_version))
                if registered is None or registered != digest(stored):
                    raise GrantError('SOURCE_RECORD_VERSION_BINDING_MISMATCH')
                # Random 128-bit event component, with independent uniqueness
                # enforcement at authoritative registration. Randomness alone
                # is not treated as a proof of collision freedom.
                event_id = f'read.{secrets.token_hex(16)}'
                receipt = issue(self._key, claims_for(
                    source_id=self.source_id, issuer_id=self.issuer_id, key_id=self.key_id,
                    record_id=spec.record_id, record_version=version, content=stored,
                    request_id=spec.request_id, nonce=spec.nonce, issued_at=now,
                    valid_until=min(now + ttl, spec.valid_until), scope=spec.scope,
                    audience=spec.audience,
                    retrieval_event_id=event_id))
                return stored, receipt

        return self._authority._issue_once(handle, self.source_id, self.issuer_id, now, builder)


@dataclass(frozen=True)
class TrustedUseContext:
    """An independently authorized local consumption intent, NOT part of agent proof."""
    intent_id: str
    scope: str
    audience: str
    now: int
    receipt_id: str

    def __post_init__(self):
        for field_name in ('intent_id', 'scope', 'audience'):
            _id(field_name, getattr(self, field_name))
        if type(self.now) is not int or self.now < 0:
            raise ValueError('INVALID_USE_TIME')
        if type(self.receipt_id) is not str or len(self.receipt_id) != 64 or any(
            ch not in '0123456789abcdef' for ch in self.receipt_id
        ):
            raise ValueError('INVALID_BOUND_RECEIPT_ID')


@dataclass(frozen=True)
class GateResult:
    provenance_status: str
    provenance_reason: str
    use_status: str = USE_NOT_REQUESTED
    use_reason: str = 'NOT_REQUESTED'
    verified_receipt_id: str | None = None
    policy_epoch: int | None = None
    verification_time: int | None = None
    audit_trace: tuple[str, ...] = field(default_factory=tuple)


class PassportGateCP11:
    def __init__(self, policy: PolicyState, authority: RequestAuthority):
        if not isinstance(policy, PolicyState) or not isinstance(authority, RequestAuthority) or authority._policy is not policy:
            raise TypeError('MATCHING_TRUSTED_POLICY_AND_AUTHORITY_REQUIRED')
        with policy._lock:
            authority._assert_canonical_locked()
        self._policy = policy
        self._authority = authority

    @staticmethod
    def _result(prov, reason, epoch, now, receipt_id=None, *, use=USE_NOT_REQUESTED, use_reason='NOT_REQUESTED', trace=()):
        return GateResult(prov, reason, use, use_reason, receipt_id, epoch, now, tuple(trace))

    def _check_locked(self, content: bytes, receipt: Receipt | None, ctx: VerifyContext) -> GateResult:
        """Caller must hold policy lock; check only, no use-journal mutation."""
        self._authority._assert_canonical_locked()
        ep = self._policy._epoch
        now = ctx.now
        if ctx.expected_event_kind != 'retrieval':
            return self._result(STATUS_UNRESOLVED, 'CP03_TRANSFORMATION_OUT_OF_SCOPE', ep, now)
        if receipt is None:
            return self._result(STATUS_UNRESOLVED, 'MISSING_RECEIPT', ep, now)
        if not isinstance(receipt, Receipt):
            return self._result(STATUS_REJECTED, 'MALFORMED_RECEIPT', ep, now)
        if type(content) is not bytes:
            return self._result(STATUS_REJECTED, 'INVALID_CONTENT_TYPE', ep, now)
        c = receipt.claims
        if c['event_kind'] != 'retrieval':
            return self._result(STATUS_UNRESOLVED, 'CP03_TRANSFORMATION_OUT_OF_SCOPE', ep, now)
        key = self._policy._keys.get((c['issuer_id'], c['key_id']))
        if key is None:
            return self._result(STATUS_UNRESOLVED, 'UNKNOWN_SIGNER', ep, now)
        if key.status == 'unknown':
            return self._result(STATUS_UNRESOLVED, 'KEY_STATUS_UNKNOWN', ep, now)
        if key.status == 'revoked':
            return self._result(STATUS_REJECTED, 'KEY_REVOKED', ep, now)
        if not key.valid_from <= c['issued_at'] < key.valid_until or not key.valid_from <= now < key.valid_until:
            return self._result(STATUS_REJECTED, 'KEY_NOT_VALID_AT_REQUIRED_TIME', ep, now)
        try:
            key.public_key.verify(base64.b64decode(receipt.signature, validate=True), _signed_bytes(c))
        except (InvalidSignature, ValueError, binascii.Error):
            return self._result(STATUS_REJECTED, 'SIGNATURE_INVALID', ep, now)
        if c['source_id'] != key.source_id or c['issuer_id'] != key.issuer_id:
            return self._result(STATUS_REJECTED, 'ISSUER_SOURCE_BINDING_MISMATCH', ep, now)
        if 'retrieval' not in key.allowed_kinds:
            return self._result(STATUS_REJECTED, 'ISSUER_OPERATION_NOT_AUTHORIZED', ep, now)
        rs = self._policy._receipt_status.get(receipt.receipt_id, 'unknown')
        if rs == 'unknown':
            return self._result(STATUS_UNRESOLVED, 'RECEIPT_STATUS_UNKNOWN', ep, now)
        if rs == 'revoked':
            return self._result(STATUS_REJECTED, 'RECEIPT_REVOKED', ep, now)
        if c['issued_at'] > now:
            return self._result(STATUS_REJECTED, 'RECEIPT_ISSUED_IN_FUTURE', ep, now)
        if now >= c['valid_until']:
            return self._result(STATUS_REJECTED, 'RECEIPT_EXPIRED', ep, now)
        expected = dict(source_id=ctx.expected_source_id, record_id=ctx.expected_record_id,
                        record_version=ctx.expected_record_version, request_id=ctx.request_id,
                        nonce=ctx.nonce, scope=ctx.scope, audience=ctx.audience,
                        event_kind=ctx.expected_event_kind)
        for name, value in expected.items():
            if c[name] != value:
                return self._result(STATUS_REJECTED, 'CONTEXT_MISMATCH_' + name.upper(), ep, now)
        if digest(content) != c['content_hash']:
            return self._result(STATUS_REJECTED, 'CONTENT_HASH_MISMATCH', ep, now)
        issuance_state = self._authority._check_issued_locked(receipt)
        if issuance_state == 'NO_AUTHORIZED_ISSUANCE_RECORD':
            return self._result(STATUS_UNRESOLVED, issuance_state, ep, now)
        if issuance_state is not None:
            return self._result(STATUS_REJECTED, issuance_state, ep, now)
        return self._result(STATUS_ESTABLISHED, 'ALL_REQUIRED_BINDINGS_VERIFIED', ep, now,
                            receipt.receipt_id, trace=('RETRIEVAL_PROOF_CONTEXT_AND_ISSUANCE_VALID',))

    @staticmethod
    def _parse(raw: str | bytes | None) -> Receipt | None:
        return None if raw is None else Receipt.from_json(raw)

    def inspect_wire(self, content: bytes, receipt_json: str | bytes | None, ctx: VerifyContext) -> GateResult:
        try:
            receipt = self._parse(receipt_json)
        except (TypeError, ValueError):
            return self._result(STATUS_REJECTED, 'RECEIPT_FORMAT_INVALID', None, ctx.now)
        with self._policy._lock:
            return self._check_locked(content, receipt, ctx)

    def _before_commit(self, receipt: Receipt) -> None:
        """No-op test seam to force deterministic same-thread interleavings."""
        return None

    def consume_wire(self, content: bytes, receipt_json: str | bytes | None,
                     ctx: VerifyContext, intent: TrustedUseContext) -> GateResult:
        # CP-09: entry-time guard must precede intent validation and receipt
        # parsing. The commit path retains its second guard under the same lock.
        with self._policy._lock:
            self._policy._forbid_builder_mutation_locked()
        if not isinstance(intent, TrustedUseContext):
            raise TypeError('TRUSTED_USE_CONTEXT_REQUIRED')
        try:
            receipt = self._parse(receipt_json)
        except (TypeError, ValueError):
            return self._result(STATUS_REJECTED, 'RECEIPT_FORMAT_INVALID', None, ctx.now,
                                use=USE_BLOCKED, use_reason='PROVENANCE_NOT_ESTABLISHED')
        with self._policy._lock:
            self._policy._forbid_builder_mutation_locked()
            res = self._check_locked(content, receipt, ctx)
            if res.provenance_status != STATUS_ESTABLISHED:
                return replace(res, use_status=USE_BLOCKED, use_reason='PROVENANCE_NOT_ESTABLISHED')
            assert receipt is not None
            if intent.now != ctx.now or intent.scope != ctx.scope or intent.audience != ctx.audience:
                return replace(res, use_status=USE_REJECTED, use_reason='USE_CONTEXT_MISMATCH')
            if intent.receipt_id != receipt.receipt_id:
                return replace(res, use_status=USE_REJECTED, use_reason='USE_RECEIPT_MISMATCH')
            # The only authorized use action in this local prototype is this journal commit.
            # The same lock serializes status modifications and commit.
            self._before_commit(receipt)
            if self._policy._epoch != res.policy_epoch:
                changed = self._check_locked(content, receipt, ctx)
                if changed.provenance_status != STATUS_ESTABLISHED:
                    return replace(changed, use_status=USE_BLOCKED, use_reason='PROVENANCE_NOT_ESTABLISHED')
                return replace(changed, provenance_status=STATUS_UNRESOLVED,
                               provenance_reason='POLICY_SNAPSHOT_CHANGED', use_status=USE_BLOCKED,
                               use_reason='PROVENANCE_NOT_ESTABLISHED')
            c = receipt.claims
            token = (c['issuer_id'], c['request_id'], c['nonce'])
            event = (c['issuer_id'], c['retrieval_event_id'])
            if (receipt.receipt_id in self._policy._used_receipts or token in self._policy._used_requests
                or event in self._policy._used_events or intent.intent_id in self._policy._use_ids):
                return replace(res, use_status=USE_REJECTED, use_reason='USE_ALREADY_CONSUMED')
            self._policy._used_receipts.add(receipt.receipt_id)
            self._policy._used_requests.add(token)
            self._policy._used_events.add(event)
            self._policy._use_ids.add(intent.intent_id)
            return replace(res, use_status=USE_AUTHORIZED, use_reason='USE_COMMITTED',
                           audit_trace=res.audit_trace + ('STATUS_AND_USE_COMMITTED_UNDER_ONE_LOCK',))

# The verification implementation is intentionally unchanged in this bounded
# constructor-only iteration; expose an explicit CP-12 import name.
PassportGateCP12 = PassportGateCP11

# CP-13 does not change the cryptographic or verification implementation.
PassportGateCP13 = PassportGateCP12