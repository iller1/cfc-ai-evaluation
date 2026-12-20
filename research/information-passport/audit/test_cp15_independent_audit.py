"""Independent CP-15 audit: stdlib clone/serialization boundaries and state conservation.

Observational tests intentionally reproduce historical/out-of-scope behavior; a PASS
on those tests is not a security assurance for the behavior being observed.
The candidate implementation is imported unchanged from a clean extraction.
"""
import copy
import gc
import io
import pickle
import weakref
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace

import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from cp15 import (PolicyState, RequestAuthority, AuthorizedSource, RequestSpec,
                  PassportGateCP13, GrantError, TrustedUseContext)
from cp14 import PolicyState as CP14Policy
from passport_cp01_reference import TrustedKey, VerifyContext

T = 1_800_155_000


def expect_denial(fn, code):
    with pytest.raises(GrantError) as caught:
        fn()
    assert str(caught.value) == code


def populated():
    cap = object()
    p = PolicyState(enrollment_admin=cap)
    private_key = Ed25519PrivateKey.generate()
    p.add_key(TrustedKey('A', 'issuerA', 'keyA', private_key.public_key(), T-30, T+300))
    auth = RequestAuthority(p)
    enrollment = p.enroll_source('issuerA', 'keyA', now=T, admin=cap)
    source = AuthorizedSource('A', 'issuerA', 'keyA', private_key, auth, p, enrollment=enrollment, now=T)
    source.put('doc', 'v1', b'confirmed-v1', now=T)
    handle = auth.grant(RequestSpec('rq1', 'nn1', 'A', 'issuerA', 'doc', 'v1', 'scope', 'reader', 'control', T-2, T+120))
    data, receipt = source.read_authorized(handle, now=T)
    gate = PassportGateCP13(p, auth)
    context = VerifyContext('A', 'doc', 'v1', 'rq1', 'nn1', 'scope', 'reader', 'retrieval', T)
    assert gate.inspect_wire(data, receipt.to_json(), context).provenance_status == 'PROVENANCE_ESTABLISHED'
    return cap,p,auth,source,gate,data,receipt,context


def snapshot(p, authority):
    # Read only the user's policy and issuance registries; ensure both value and object identities stay stable.
    out = {}
    for owner in (p, authority):
        for name, value in vars(owner).items():
            if isinstance(value, dict):
                out[(id(owner), name)] = (id(value), dict(value))
            elif isinstance(value, (set, list)):
                out[(id(owner), name)] = (id(value), value.copy())
            else:
                out[(id(owner), name)] = (id(value), value)
    return out


def assert_snapshot(p, authority, earlier):
    assert snapshot(p, authority) == earlier


@pytest.mark.parametrize('operation, code', [
    (lambda p: p.__copy__(), 'POLICY_COPY_FORBIDDEN'),
    (lambda p: p.__deepcopy__({}), 'POLICY_COPY_FORBIDDEN'),
    (lambda p: p.__reduce__(), 'POLICY_SERIALIZATION_FORBIDDEN'),
    (lambda p: p.__getstate__(), 'POLICY_SERIALIZATION_FORBIDDEN'),
])
def test_direct_refusal_hooks(operation, code):
    p=PolicyState(enrollment_admin=object())
    before=dict(vars(p))
    expect_denial(lambda: operation(p),code)
    assert vars(p)==before


@pytest.mark.parametrize('protocol',range(pickle.HIGHEST_PROTOCOL + 1))
def test_reduce_ex_explicit_protocols(protocol):
    p=PolicyState(enrollment_admin=object())
    expect_denial(lambda:p.__reduce_ex__(protocol),'POLICY_SERIALIZATION_FORBIDDEN')


@pytest.mark.parametrize('protocol',range(pickle.HIGHEST_PROTOCOL + 1))
def test_direct_pickle_each_protocol(protocol):
    p=PolicyState(enrollment_admin=object())
    expect_denial(lambda:pickle.dumps(p,protocol=protocol),'POLICY_SERIALIZATION_FORBIDDEN')


CONTAINERS = [
    ('list', lambda p: [p]),
    ('tuple', lambda p: (3,p)),
    ('dict', lambda p: {'active':p}),
    ('nested-dict-list', lambda p: {'layers': [42, {'policy':p}]}),
    ('deque', lambda p: deque((p,))),
]


@pytest.mark.parametrize('protocol',range(pickle.HIGHEST_PROTOCOL + 1))
@pytest.mark.parametrize('name, wrap',CONTAINERS,ids=[x[0] for x in CONTAINERS])
def test_nested_pickle_denied_in_every_protocol(name,wrap,protocol):
    p=PolicyState(enrollment_admin=object())
    expect_denial(lambda:pickle.dumps(wrap(p),protocol=protocol),'POLICY_SERIALIZATION_FORBIDDEN')


@pytest.mark.parametrize('name, wrap',CONTAINERS,ids=[x[0] for x in CONTAINERS])
def test_nested_deepcopy_denied(name,wrap):
    p=PolicyState(enrollment_admin=object())
    expect_denial(lambda:copy.deepcopy(wrap(p)),'POLICY_COPY_FORBIDDEN')


@pytest.mark.parametrize('code, operation',[
    ('POLICY_COPY_FORBIDDEN',lambda p:copy.copy(p)),
    ('POLICY_COPY_FORBIDDEN',lambda p:copy.deepcopy(p)),
    ('POLICY_SERIALIZATION_FORBIDDEN',lambda p:pickle.dumps(p)),
    ('POLICY_SERIALIZATION_FORBIDDEN',lambda p:pickle.Pickler(io.BytesIO()).dump(p)),
    ('POLICY_SERIALIZATION_FORBIDDEN',lambda p:pickle.dumps({'receipt_owner':p})),
])
def test_denial_preserves_live_provenance_registration_and_consumption(code,operation):
    cap,p,auth,source,gate,data,receipt,context=populated()
    # Include an existing one-time use; a failed clone must not reopen it.
    intent=TrustedUseContext('intent1','scope','reader',T,receipt.receipt_id)
    assert gate.consume_wire(data,receipt.to_json(),context,intent).use_status=='USE_AUTHORIZED'
    earlier=snapshot(p,auth)
    expect_denial(lambda:operation(p),code)
    assert_snapshot(p,auth,earlier)
    assert gate.inspect_wire(data,receipt.to_json(),context).provenance_status=='PROVENANCE_ESTABLISHED'
    assert gate.consume_wire(data,receipt.to_json(),context,replace(intent,intent_id='intent2')).use_reason=='USE_ALREADY_CONSUMED'
    expect_denial(lambda:PolicyState(enrollment_admin=cap),'ENROLLMENT_ADMIN_ALREADY_BOUND')


def test_failed_copy_does_not_prevent_follow_up_authorized_read():
    cap,p,auth,source,gate,_,_,ctx=populated()
    for op,err in [(lambda:copy.copy(p),'POLICY_COPY_FORBIDDEN'),
                   (lambda:copy.deepcopy(p),'POLICY_COPY_FORBIDDEN'),
                   (lambda:pickle.dumps(p),'POLICY_SERIALIZATION_FORBIDDEN')]:
        expect_denial(op,err)
    h=auth.grant(RequestSpec('rq2','nn2','A','issuerA','doc','v1','scope','reader','control',T-2,T+120))
    data,receipt=source.read_authorized(h,now=T)
    ctx2=replace(ctx,request_id='rq2',nonce='nn2')
    assert gate.inspect_wire(data,receipt.to_json(),ctx2).provenance_status=='PROVENANCE_ESTABLISHED'


def test_persistent_pickle_stream_denial_does_not_change_owner():
    cap,p,auth,*_=populated()
    earlier=snapshot(p,auth)
    stream=io.BytesIO()
    pickler=pickle.Pickler(stream,protocol=pickle.HIGHEST_PROTOCOL)
    expect_denial(lambda:pickler.dump(p),'POLICY_SERIALIZATION_FORBIDDEN')
    assert_snapshot(p,auth,earlier)
    expect_denial(lambda:PolicyState(enrollment_admin=cap),'ENROLLMENT_ADMIN_ALREADY_BOUND')


def test_uninitialized_object_refuses_standard_copy_and_serialization():
    p=PolicyState.__new__(PolicyState)
    assert vars(p)=={}
    expect_denial(lambda:copy.copy(p),'POLICY_COPY_FORBIDDEN')
    expect_denial(lambda:copy.deepcopy(p),'POLICY_COPY_FORBIDDEN')
    expect_denial(lambda:pickle.dumps(p),'POLICY_SERIALIZATION_FORBIDDEN')
    assert vars(p)=={}


def test_subclass_inherits_refusals_without_override():
    class Child(PolicyState): pass
    p=Child(enrollment_admin=object())
    expect_denial(lambda:copy.copy(p),'POLICY_COPY_FORBIDDEN')
    expect_denial(lambda:copy.deepcopy(p),'POLICY_COPY_FORBIDDEN')
    expect_denial(lambda:pickle.dumps(p),'POLICY_SERIALIZATION_FORBIDDEN')


def test_parallel_denials_and_new_policy_ownership():
    cap=object(); p=PolicyState(enrollment_admin=cap)
    def one(i):
        op=[lambda:copy.copy(p),lambda:copy.deepcopy(p),lambda:pickle.dumps(p)][i%3]
        try:op()
        except GrantError as e:return str(e)
        return 'UNEXPECTED_SUCCESS'
    with ThreadPoolExecutor(max_workers=16) as executor:
        actual=list(executor.map(one,range(90)))
    assert actual.count('POLICY_COPY_FORBIDDEN')==60
    assert actual.count('POLICY_SERIALIZATION_FORBIDDEN')==30
    expect_denial(lambda:PolicyState(enrollment_admin=cap),'ENROLLMENT_ADMIN_ALREADY_BOUND')


def test_failed_copy_does_not_keep_ephemeral_policy_alive():
    cap=object()
    def ephemeral():
        p=PolicyState(enrollment_admin=cap)
        w=weakref.ref(p)
        expect_denial(lambda:copy.copy(p),'POLICY_COPY_FORBIDDEN')
        expect_denial(lambda:pickle.dumps(p),'POLICY_SERIALIZATION_FORBIDDEN')
        return w
    ref=ephemeral();gc.collect()
    assert ref() is None
    p2=PolicyState(enrollment_admin=cap)
    assert p2._enrollment_admin is cap


# Labeled observations: expected out-of-scope/historic behavior, NOT candidate assurances.

def test_observation_historical_cp14_copy_still_possible():
    cap=object(); p=CP14Policy(enrollment_admin=cap)
    q=copy.copy(p)
    assert q is not p and q._enrollment_admin is cap


def test_observation_container_shallow_copy_retains_same_policy_reference():
    p=PolicyState(enrollment_admin=object())
    out=copy.copy({'policies':[p]})
    assert out is not None and out['policies'][0] is p


def test_observation_private_state_is_not_a_process_isolation_boundary():
    p=PolicyState(enrollment_admin=object())
    assert vars(p)['_enrollment_admin'] is p._enrollment_admin