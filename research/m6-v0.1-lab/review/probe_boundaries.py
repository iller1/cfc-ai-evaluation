"""Local, synthetic review probes. Run only against a fresh extracted candidate.
ReferenceGate is DIAGNOSTIC; native C# is not run by this script.
"""
import argparse, json, pathlib, sqlite3, sys, tempfile
from contextlib import closing
from datetime import timedelta
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID
p=argparse.ArgumentParser();p.add_argument('candidate');a=p.parse_args()
root=pathlib.Path(a.candidate).resolve()
sys.path.insert(0,str(root));sys.path.insert(0,str(root/'baseline'))
import secure_gate as g, test_candidate as t, atomic_lab as legacy
key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
now=g.utc();name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'M6 review synthetic only')])
cert=x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now-timedelta(days=1)).not_valid_after(now+timedelta(days=1)).sign(key,hashes.SHA256())
f=t.fixture(key,cert)
results=[]
def record(id,observed,meaning):results.append(dict(id=id,observed=observed,meaning=meaning))
with tempfile.TemporaryDirectory() as d:
    d=pathlib.Path(d)
    old=d/'legacy.db';legacy.setup(old)
    actual=legacy.commit(old,'ELIGIBLE_FOR_ATOMIC_GATE_ONLY','A1','I1','N1','synthetic payload',100)
    record('P01_LEGACY_OWN_SCHEMA',dict(result=actual,effects=t.count(old)),'Legacy callable commits its isolated synthetic DB without RSA; not deployable.')
    db=d/'secure.db';g.setup(db);t.provision(db,f)
    try: actual=legacy.commit(db,'ELIGIBLE_FOR_ATOMIC_GATE_ONLY','A1','I1','N1','synthetic payload',100)
    except sqlite3.Error as ex:actual=type(ex).__name__+': '+str(ex)
    record('P02_LEGACY_SECURE_SCHEMA',dict(result=actual,effects=t.count(db)),'Unchanged schemas incompatible: legacy API did not commit to new DB in this probe.')
    # Native runtime unavailable in local Linux; real Gate must fail closed.
    if sys.platform!='win32':
        gate=g.Gate(db,f['trust']); actual=gate.commit(**t.args(f))
        record('P03_NATIVE_UNAVAILABLE',dict(result=actual,status=gate.verifier_status,effects=t.count(db)),'Actual Gate denies on unavailable runtime; this is not Windows E2E.')
    # Two signed distinct intents with same nonce: no additional effect, but generic DUPLICATE.
    one=t.fixture(key,cert,intent='I1',nonce='D'*64,approval='A1')
    two=t.fixture(key,cert,intent='I2',nonce='D'*64,approval='A2')
    collision=d/'collision.db';g.setup(collision);t.provision(collision,one);t.provision(collision,two)
    outcomes=[t.call('reference',collision,k) for k in (one,two)]
    with closing(g.connect(collision)) as c: stored=c.execute('SELECT intent,nonce,approval FROM effects').fetchall()
    record('P04_NONCE_COLLISION_REFERENCE',dict(outcomes=outcomes,effects=t.count(collision),stored=stored),'Reference path: second intent not executed; generic DUPLICATE is not proof of same completed operation.')
    # Correctly provisioned admin DB but forged report present is insufficient; positive control unaffected.
    report=d/'report.db';g.setup(report);t.provision(report,f)
    (d/'M6_AC_RESULTS.json').write_text('{"actual":"ELIGIBLE_FOR_ATOMIC_GATE_ONLY","pass":true}')
    bad=t.call('reference',report,f,signature=b'forged')
    good=t.call('reference',report,f)
    record('P05_REPORT_REFERENCE',dict(outcomes=[bad,good],effects=t.count(report)),'Diagnostic signed request matters; report neither grants nor vetoes authority.')
print(json.dumps(dict(scope='AI-assisted local synthetic probes; not native C# reproduction',results=results),indent=2))
