"""Fixed-fixture integration characterization, not a production trust boundary."""
import base64, hashlib, json, pathlib, tempfile
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from atomic_lab import setup, commit, connection
ROOT=pathlib.Path(__file__).resolve().parent

def run(report):
    fixtures=json.loads((ROOT/'fixtures.json').read_text())
    assert report['version']=='0.3'
    assert report['source_sha256'].upper()==hashlib.sha256((ROOT/'M6AuthorizationCore_v0.3.cs').read_bytes()).hexdigest().upper()
    assert [r['id'] for r in report['results']]==[r['id'] for r in fixtures]
    rows=[]
    for f,r in zip(fixtures,report['results']):
        assert r['expected']==f['expected'] and r['actual']==f['expected'] and r['pass'] is True
        # Only the pinned positive fixture is admitted by this separate lab policy.
        # All others are sent to the gate with their actual verifier decision.
        with tempfile.TemporaryDirectory() as d:
            p=str(pathlib.Path(d)/'lab.db'); setup(p)
            payload=base64.b64decode(f['payload']).decode('ascii') if f['payload'] is not None else ''
            actual=commit(p,r['actual'],'A1','I1','N1',payload,100)
            with connection(p) as c: effects=c.execute('SELECT COUNT(*) FROM effects').fetchone()[0]
            expected='COMMITTED' if f['id']=='AC01' else 'DENY'
            rows.append(dict(id=f['id'],verifier=r['actual'],actual=actual,expected=expected,effects=effects,passed=actual==expected and effects==int(expected=='COMMITTED')))
    return rows
if __name__=='__main__':
    rows=run(json.loads((ROOT/'M6_AC_RESULTS.json').read_text(encoding='utf-8-sig')))
    result=dict(scope='fixed fixtures; local report handoff; synthetic approval and clock; no independent authority',results=rows,passed=sum(r['passed'] for r in rows),total=len(rows))
    (ROOT/'M6_BRIDGE_RESULTS.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2));raise SystemExit(0 if all(r['passed'] for r in rows) else 1)
