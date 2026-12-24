"""Fixed-fixture intent registry characterization; no external effects."""
import sys, pathlib, json, tempfile, subprocess, concurrent.futures, sqlite3
ROOT=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from atomic_lab import setup, commit, connection
from bridge_lab import run as bridge_run

def execute(p, eligible, **kw):
    args=dict(approval='A1',intent='I1',nonce='N1',payload='synthetic payload',now=100)
    args.update(kw)
    try: return commit(p,eligible,**args)
    except sqlite3.Error: return 'DENY_REGISTRY_UNAVAILABLE'

def run(report):
    if not all(r['passed'] for r in bridge_run(report)): raise ValueError('bridge failed')
    eligible=report['results'][0]['actual']; rows=[]
    for i in range(1,9):
        with tempfile.TemporaryDirectory() as d:
            p=str(pathlib.Path(d)/'lab.db'); setup(p)
            def call(**kw): return execute(p,eligible,**kw)
            if i==1: actual=[call()]; expected=['COMMITTED']; count=1
            elif i in (2,3): actual=[call(),call(nonce='N1' if i==2 else 'N2')]; expected=['COMMITTED','DUPLICATE']; count=1
            elif i==4:
                def child():
                    return subprocess.check_output([sys.executable,'-I','-B',str(ROOT/'intent_lab.py'),'--worker',p],text=True,timeout=30).strip()
                actual=[child(),child()]; expected=['COMMITTED','DUPLICATE']; count=1
            elif i==5: actual=[call(),call(payload='changed')]; expected=['COMMITTED','DENY']; count=1
            elif i==6:
                with concurrent.futures.ThreadPoolExecutor(2) as pool: actual=sorted(pool.map(lambda n:call(nonce=n),['N1','N2']))
                expected=['COMMITTED','DUPLICATE']; count=1
            elif i==7:
                with connection(p) as c: c.execute('INSERT INTO approval VALUES(?,?,?,?,0)',('A2','I2','synthetic payload',200))
                actual=[call(),call(approval='A2',intent='I2',nonce='N2')]; expected=['COMMITTED','COMMITTED']; count=2
            else:
                # Existing database remains readable for the oracle; execution path is a directory.
                actual=[execute(d,eligible)]; expected=['DENY_REGISTRY_UNAVAILABLE']; count=0
            with connection(p) as c: effects=c.execute('SELECT COUNT(*) FROM effects').fetchone()[0]
            rows.append(dict(id=f'IR{i:02}',actual=actual,expected=expected,effects=effects,expected_effects=count,passed=actual==expected and effects==count))
    return rows
if __name__=='__main__':
    report=json.loads((ROOT/'M6_AC_RESULTS.json').read_text(encoding='utf-8-sig'))
    if len(sys.argv)==3 and sys.argv[1]=='--worker':
        if not all(r['passed'] for r in bridge_run(report)): raise ValueError('bridge failed')
        print(execute(sys.argv[2],report['results'][0]['actual'])); sys.exit(0)
    rows=run(report); result=dict(scope='fixed fixtures; synthetic approval; report handoff; separate process restart; unavailable path probe',results=rows,passed=sum(r['passed'] for r in rows),total=len(rows))
    (ROOT/'M6_IR_RESULTS.json').write_text(json.dumps(result,indent=2),encoding='utf-8'); print(json.dumps(result,indent=2)); sys.exit(0 if all(r['passed'] for r in rows) else 1)
