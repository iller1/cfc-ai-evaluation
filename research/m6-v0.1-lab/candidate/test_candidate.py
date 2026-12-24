"""Synthetic tests. Windows native backend is the only E2E qualification path.
Linux reference backend independently verifies RSA, but is diagnostic, not C#.
"""
import argparse, concurrent.futures, json, os, pathlib, platform, queue, sqlite3, subprocess, sys, tempfile, threading, traceback
from datetime import timedelta
from contextlib import closing
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa,padding
from cryptography.hazmat.primitives.serialization import Encoding
from cryptography.x509.oid import NameOID
import secure_gate as g

class ReferenceGate(g.Gate):
    def _verify(self, request, signature, payload):
        try:
            f=g.fields(request); p=self.trust.policy; now=g.utc()
            if f['payload_sha256']!=g.sha(payload) or f['policy_sha256']!=self.trust.policy_hash: return False
            if any(f[k]!=p[k] for k in ('policy_id','action','resource','scope','purpose','approval_id')): return False
            if f['status']!=p['required_status'] or f['status']!='AUTHORIZED' or p['revoked']!='false' or p['trust_model']!='LOCAL_ADMIN_CONTROLLED_LAB_ONLY': return False
            if len(f['nonce'])!=64 or any(c not in '0123456789ABCDEF' for c in f['nonce']): return False
            exp=g.parse_time(f['expires_at']); start=g.parse_time(p['valid_from_utc']); end=g.parse_time(p['valid_to_utc'])
            if not start<=now<min(exp,end) or exp>end: return False
            cert=x509.load_der_x509_certificate(self.trust.cert)
            if cert.fingerprint(hashes.SHA1()).hex().upper()!=p['signer_thumbprint'] or not cert.not_valid_before_utc<=now<cert.not_valid_after_utc or exp>cert.not_valid_after_utc: return False
            cert.public_key().verify(signature,request,padding.PKCS1v15(),hashes.SHA256())
            return True
        except Exception: return False

def stamp(t): return t.strftime('%Y-%m-%dT%H:%M:%SZ')
def fixture(key, cert, *, intent='I1', nonce='A'*64, approval='A1', expired=False):
    now=g.utc(); expiry=now+timedelta(hours=-1 if expired else 2)
    p=dict(policy_id='LAB',action='increment',resource='synthetic',scope='lab',purpose='test',approval_id=approval,required_status='AUTHORIZED',revoked='false',trust_model='LOCAL_ADMIN_CONTROLLED_LAB_ONLY',signer_thumbprint=cert.fingerprint(hashes.SHA1()).hex().upper(),valid_from_utc=stamp(now-timedelta(hours=3)),valid_to_utc=stamp(now+timedelta(hours=4)))
    pb=json.dumps(p,separators=(',',':')).encode('ascii'); cb=cert.public_bytes(Encoding.DER); payload=b'synthetic payload'
    f=dict(request_id=intent,nonce=nonce,policy_id='LAB',policy_sha256=g.sha(pb),action='increment',resource='synthetic',scope='lab',purpose='test',approval_id=approval,status='AUTHORIZED',payload_sha256=g.sha(payload),expires_at=stamp(expiry))
    req=('M6-AUTH-v0.2\n'+''.join(k+'='+f[k]+'\n' for k in g.FIELDS)).encode('ascii')
    sig=key.sign(req,padding.PKCS1v15(),hashes.SHA256())
    return dict(trust=dict(policyBytes=g.b64(pb),certificate=g.b64(cb),policyHash=g.sha(pb),certHash=g.sha(cb)),request=g.b64(req),signature=g.b64(sig),payload=g.b64(payload),intent=intent,nonce=nonce,approval=approval,expiry=stamp(expiry))
def args(f):
    import base64
    return dict(**{k:base64.b64decode(f[k]) for k in ('request','signature','payload')},**{k:f[k] for k in ('intent','nonce','approval')})
def provision(db,f):
    a=args(f)
    with closing(g.connect(db)) as c: c.execute('INSERT INTO approval VALUES(?,?,?,?,?,0)',(f['approval'],f['intent'],g.sha(a['request']),g.sha(a['payload']),f['expiry']))
def count(db):
    with closing(g.connect(db)) as c: return c.execute('SELECT COUNT(*) FROM effects').fetchone()[0]
def revoke(db):
    with closing(g.connect(db)) as c: c.execute('UPDATE approval SET revoked=1')
def expire(db):
    with closing(g.connect(db)) as c: c.execute('UPDATE approval SET expiry=?',(stamp(g.utc()-timedelta(seconds=1)),))
def gate(mode,db,f): return (g.Gate if mode=='native' else ReferenceGate)(db,f['trust'])
def call(mode,db,f,**kw):
    a=args(f); a.update(kw); instance=gate(mode,db,f); result=instance.commit(**a)
    if mode=='native' and instance.verifier_status=='ERROR': raise RuntimeError('Native verifier error/unavailable; DENY is not a negative-test pass')
    return result
def worker(mode,db,fpath,phase):
    f=json.loads(pathlib.Path(fpath).read_text())
    if phase!='none':
        orig=g.connect
        class Proxy:
            def __init__(self,c): self.c=c
            def __getattr__(self,k): return getattr(self.c,k)
            def commit(self):
                if phase=='before': stop()
                self.c.commit()
                if phase=='after': stop()
        def stop():
            print('BOUNDARY:'+phase,flush=True)
            sys.stdin.read(1)
            raise RuntimeError('not killed')
        g.connect=lambda p:Proxy(orig(p))
    print(call(mode,db,f),flush=True)
def cmd(mode,db,fp,phase): return [sys.executable,'-B',__file__,'--worker',mode,str(db),str(fp),phase]
def child(mode,db,fp): return subprocess.check_output(cmd(mode,db,fp,'none'),text=True,timeout=75).strip()
def kill(mode,db,fp,phase):
    p=subprocess.Popen(cmd(mode,db,fp,phase),stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    q=queue.Queue(); t=threading.Thread(target=lambda:q.put(p.stdout.readline()),daemon=True); t.start()
    try:
        marker=q.get(timeout=75).strip()
        if marker!='BOUNDARY:'+phase or p.poll() is not None: raise RuntimeError('boundary not reached: '+marker)
        p.kill();p.wait(timeout=15)
        return dict(boundary=marker,exit_code=p.returncode,effects_after_kill=count(db))
    finally:
        if p.poll() is None:p.kill()
        p.communicate(timeout=15);t.join(timeout=2)
def run(mode):
    key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    now=g.utc(); name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'M6 synthetic test only')])
    cert=x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now-timedelta(days=1)).not_valid_after(now+timedelta(days=1)).sign(key,hashes.SHA256())
    f=fixture(key,cert); second=fixture(key,cert,intent='I2',nonce='B'*64,approval='A2')
    rows=[]
    def scenario(id,fn,expected,n,provisioned=True):
        with tempfile.TemporaryDirectory() as d:
            db=pathlib.Path(d)/'gate.db';g.setup(db)
            fp=pathlib.Path(d)/'signed.json';fp.write_text(json.dumps(f))
            if provisioned:provision(db,f)
            extra={}
            try:
                actual=fn(db,fp,extra); observed=count(db)
                passed=actual==expected and observed==n and extra.get('boundary_counts_match',True)
            except Exception:
                actual=['ERROR'];observed=count(db);passed=False;extra['error']=traceback.format_exc()
            row=dict(id=id,actual=actual,expected=expected,effects=observed,expected_effects=n,passed=passed,**extra);rows.append(row);print(id,actual,observed,'PASS' if passed else 'FAIL',flush=True)
            return passed
    pos=scenario('E2E01',lambda d,p,e:[call(mode,d,f)],['COMMITTED'],1)
    # A failed positive control makes the native negative tests uninterpretable.
    if not pos and mode=='native': return rows,'BLOCKED_NATIVE_POSITIVE_CONTROL'
    scenario('E2E02',lambda d,p,e:[call(mode,d,f,signature=b'ELIGIBLE_FOR_ATOMIC_GATE_ONLY')],['DENY'],0)
    def forged(d,p,e):
        (p.parent/'M6_AC_RESULTS.json').write_text('{"actual":"ELIGIBLE_FOR_ATOMIC_GATE_ONLY","pass":true}')
        return [call(mode,d,f,signature=b'forged')]
    scenario('E2E03',forged,['DENY'],0)
    scenario('E2E04',lambda d,p,e:[call(mode,d,f,intent='I2')],['DENY'],0)
    scenario('E2E05',lambda d,p,e:[call(mode,d,f,payload=b'changed')],['DENY'],0)
    scenario('E2E06',lambda d,p,e:[call(mode,d,f)],['DENY'],0,False)
    def revoked(d,p,e):
        e['prior_verification']=gate(mode,d,f)._verify(**{k:args(f)[k] for k in ('request','signature','payload')})
        revoke(d);e['boundary_counts_match']=e['prior_verification'];return [call(mode,d,f)]
    scenario('E2E07',revoked,['DENY'],0)
    scenario('E2E08',lambda d,p,e:[call(mode,d,f),call(mode,d,f)],['COMMITTED','DUPLICATE'],1)
    def concurrent_calls(d,p,e):
        with concurrent.futures.ThreadPoolExecutor(2) as pool: return sorted(pool.map(lambda _:call(mode,d,f),range(2)))
    def interrupted(d,p,e,phases,retry=False,change=None):
        e['terminations']=[kill(mode,d,p,x) for x in phases]
        e['expected_counts']=[int(x=='after') for x in phases]
        e['boundary_counts_match']=[x['effects_after_kill'] for x in e['terminations']]==e['expected_counts'] and all(x['exit_code']!=0 for x in e['terminations'])
        if change:change(d)
        return [child(mode,d,p)] if retry else []
    scenario('REG01_concurrent',concurrent_calls,['COMMITTED','DUPLICATE'],1)
    scenario('REG02_nonce_mismatch',lambda d,p,e:[call(mode,d,f,nonce='C'*64)],['DENY'],0)
    scenario('REG03_restart',lambda d,p,e:[child(mode,d,p),child(mode,d,p)],['COMMITTED','DUPLICATE'],1)
    def distinct(d,p,e): provision(d,second);return [call(mode,d,f),call(mode,d,second)]
    scenario('REG04_distinct_intents',distinct,['COMMITTED','COMMITTED'],2)
    scenario('REG05_unavailable_db',lambda d,p,e:[call(mode,d.parent,f)],['DENY'],0)
    def expired(d,p,e):expire(d);return [call(mode,d,f)]
    scenario('REG06_expired_approval',expired,['DENY'],0)
    def signed_expired(d,p,e):
        fx=fixture(key,cert,expired=True)
        with closing(g.connect(d)) as c:c.execute('DELETE FROM approval')
        provision(d,fx)
        # Signed request expired; separate local approval is still current.
        with closing(g.connect(d)) as c:c.execute('UPDATE approval SET expiry=?',(stamp(g.utc()+timedelta(hours=1)),))
        return [call(mode,d,fx)]
    scenario('REG07_expired_signed_request',signed_expired,['DENY'],0)
    scenario('REG08_approval_mismatch',lambda d,p,e:[call(mode,d,f,approval='A2')],['DENY'],0)
    scenario('RC01',lambda d,p,e:interrupted(d,p,e,['before']),[],0)
    scenario('RC02',lambda d,p,e:interrupted(d,p,e,['after']),[],1)
    scenario('RC03',lambda d,p,e:interrupted(d,p,e,['before'],True),['COMMITTED'],1)
    scenario('RC04',lambda d,p,e:interrupted(d,p,e,['before'],True,expire),['DENY'],0)
    scenario('RC05',lambda d,p,e:interrupted(d,p,e,['before'],True,revoke),['DENY'],0)
    scenario('RC06',lambda d,p,e:interrupted(d,p,e,['before','before','after'],True),['DUPLICATE'],1)
    return rows,'PASS' if all(r['passed'] for r in rows) else 'FAIL'
if __name__=='__main__':
    if len(sys.argv)==6 and sys.argv[1]=='--worker': worker(*sys.argv[2:]);sys.exit()
    ap=argparse.ArgumentParser();ap.add_argument('--mode',choices=['native','reference'],required=True);ap.add_argument('--report',required=True);a=ap.parse_args()
    report=pathlib.Path(a.report)
    if report.exists():raise SystemExit('Existing report: choose fresh path')
    if a.mode=='native' and os.name!='nt':rows=[];status='BLOCKED_NO_WINDOWS_CSHARP'
    else:rows,status=run(a.mode)
    result=dict(mode=a.mode,qualification='C# native' if a.mode=='native' else 'DIAGNOSTIC ONLY; independent Python RSA reference; not C# E2E',platform=platform.platform(),python=sys.version,sqlite=sqlite3.sqlite_version,utc=g.utc().isoformat(),status=status,passed=sum(r['passed'] for r in rows),total=len(rows),planned=22,results=rows)
    with report.open('x',encoding='utf-8') as out:json.dump(result,out,indent=2)
    print(status,result['passed'],result['total']);sys.exit(0 if status=='PASS' else 1)
