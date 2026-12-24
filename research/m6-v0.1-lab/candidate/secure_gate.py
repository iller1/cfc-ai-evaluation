"""Synthetic SQLite gate. Trust configuration, code, DB and OS clock are administrator-owned.
Untrusted callers supply only signed request, signature, payload and intended operation.
No external effects. No report or text decision is accepted as authority.
"""
import base64, hashlib, json, os, pathlib, sqlite3, subprocess
from datetime import datetime, timezone
from contextlib import closing
ROOT = pathlib.Path(__file__).resolve().parent
FIELDS = ('request_id','nonce','policy_id','policy_sha256','action','resource','scope','purpose','approval_id','status','payload_sha256','expires_at')
CORE_SHA = '88d8071487da70fac2a0cc0ecdf19e158a39ce50d48c15dd9058ff57a842c16c'
def sha(b): return hashlib.sha256(b).hexdigest().upper()
def utc(): return datetime.now(timezone.utc)
def parse_time(s): return datetime.strptime(s,'%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
def fields(raw):
    if type(raw) is not bytes or not 0<len(raw)<=4096 or not raw.endswith(b'\n'): raise ValueError('format')
    if any(b==0 or b==13 or b>127 for b in raw): raise ValueError('encoding')
    lines=raw[:-1].decode('ascii').split('\n')
    if len(lines)!=13 or lines[0]!='M6-AUTH-v0.2': raise ValueError('schema')
    out={}
    for k,line in zip(FIELDS,lines[1:]):
        if not line.startswith(k+'=') or not line[len(k)+1:]: raise ValueError('field')
        out[k]=line[len(k)+1:]
    return out
def connect(path):
    c=sqlite3.connect(path,timeout=30,isolation_level=None)
    c.execute('PRAGMA synchronous=FULL')
    return c
def setup(path):
    with closing(connect(path)) as c:
        c.executescript('''CREATE TABLE approval(id TEXT PRIMARY KEY, intent TEXT NOT NULL, request_sha TEXT NOT NULL, payload_sha TEXT NOT NULL, expiry TEXT NOT NULL, revoked INTEGER NOT NULL CHECK(revoked IN (0,1)));
        CREATE TABLE effects(intent TEXT PRIMARY KEY, nonce TEXT UNIQUE NOT NULL, approval TEXT UNIQUE NOT NULL, request_sha TEXT NOT NULL);''')
class Trust:
    """Administrator provisioning only; never constructed from an execution request."""
    def __init__(self, config):
        self.policy_bytes=base64.b64decode(config['policyBytes'],validate=True)
        self.cert=base64.b64decode(config['certificate'],validate=True)
        self.policy=json.loads(self.policy_bytes)
        self.policy_hash=config['policyHash']; self.cert_hash=config['certHash']
        if sha(self.policy_bytes)!=self.policy_hash or sha(self.cert)!=self.cert_hash: raise ValueError('trust pin mismatch')
        if type(self.policy) is not dict or any(type(k) is not str or type(v) is not str for k,v in self.policy.items()): raise ValueError('policy')
    def wire(self, request, signature, payload):
        return dict(request=b64(request),signature=b64(signature),payload=b64(payload),policyBytes=b64(self.policy_bytes),certificate=b64(self.cert),policy=self.policy,policyHash=self.policy_hash,certHash=self.cert_hash)
def b64(x): return base64.b64encode(x).decode('ascii')
class Gate:
    def __init__(self, path, trusted_config):
        self.path=pathlib.Path(path).resolve()
        self.trust=Trust(trusted_config)
        self.verifier_status="NOT_RUN"
    def _verify(self, request, signature, payload):
        # Fixed Windows system PowerShell path, fixed source + script, no shell.
        # A trusted installation/OS is an explicit prerequisite.
        self.verifier_status='ERROR'
        if os.name!='nt': return False
        ps=pathlib.Path(os.environ.get('SystemRoot',r'C:\Windows'))/'System32/WindowsPowerShell/v1.0/powershell.exe'
        if sha((ROOT/'baseline/M6AuthorizationCore_v0.3.cs').read_bytes()).lower()!=CORE_SHA: return False
        r=subprocess.run([str(ps),'-NoProfile','-NonInteractive','-ExecutionPolicy','Bypass','-File',str(ROOT/'VERIFY_LIVE.ps1')],input=json.dumps(self.trust.wire(request,signature,payload)),text=True,encoding='ascii',capture_output=True,timeout=45,cwd=ROOT)
        if r.stdout.strip() or r.stderr.strip() or r.returncode not in (0,10): return False
        self.verifier_status='ACCEPTED' if r.returncode==0 else 'DENIED'
        return r.returncode==0
    def commit(self, request, signature, payload, *, intent, nonce, approval):
        self.verifier_status='NOT_RUN'
        try:
            if any(type(x) is not bytes for x in (request,signature,payload)) or len(signature)>8192 or len(payload)>16384: return 'DENY'
            f=fields(request)
            if (f['request_id'],f['nonce'],f['approval_id'])!=(intent,nonce,approval): return 'DENY'
            if sha(payload)!=f['payload_sha256']: return 'DENY'
            if not self.path.is_file(): return 'DENY'
            with closing(connect(self.path)) as c:
                c.execute('BEGIN IMMEDIATE')
                a=c.execute('SELECT intent,request_sha,payload_sha,expiry,revoked FROM approval WHERE id=?',(approval,)).fetchone()
                if not a or a[:3]!=(intent,sha(request),sha(payload)) or a[4]!=0: return 'DENY'
                # Verification is synchronous while the authority/effect writer lock is held.
                if not self._verify(request,signature,payload): return 'DENY'
                if utc()>=min(parse_time(a[3]),parse_time(f['expires_at']),parse_time(self.trust.policy['valid_to_utc'])): return 'DENY'
                if c.execute('SELECT 1 FROM effects WHERE intent=? OR nonce=? OR approval=?',(intent,nonce,approval)).fetchone(): return 'DUPLICATE'
                c.execute('INSERT INTO effects VALUES(?,?,?,?)',(intent,nonce,approval,sha(request)))
                c.commit()
                return 'COMMITTED'
        except (ValueError,TypeError,KeyError,sqlite3.Error,OSError,subprocess.SubprocessError,OverflowError):
            return 'DENY'
