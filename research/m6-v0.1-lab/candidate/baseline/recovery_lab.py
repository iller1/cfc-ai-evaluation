"""Process termination characterization of unchanged atomic_lab; synthetic only."""
import sys, pathlib, subprocess, tempfile, json, os
ROOT=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from atomic_lab import setup, commit, connection
from bridge_lab import run as bridge_run

def eligibility():
    report=json.loads((ROOT/'M6_AC_RESULTS.json').read_text(encoding='utf-8-sig'))
    if not all(r['passed'] for r in bridge_run(report)): raise RuntimeError('bridge failed')
    return report['results'][0]['actual']

def worker(p, phase, now):
    import atomic_lab
    from contextlib import contextmanager
    original=atomic_lab.connection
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
        raise RuntimeError('expected parent termination')
    @contextmanager
    def wrapped(*a,**kw):
        with original(*a,**kw) as c: yield Proxy(c)
    eligible=eligibility()
    atomic_lab.connection=wrapped
    print(commit(p,eligible,'A1','I1','N1','synthetic payload',now),flush=True)

def count(p):
    with connection(p) as c: return c.execute('SELECT COUNT(*) FROM effects').fetchone()[0]

def kill_at(p,phase):
    import queue, threading
    child=subprocess.Popen([sys.executable,'-I','-B',__file__,'--worker',p,phase,'100'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    q=queue.Queue()
    t=threading.Thread(target=lambda:q.put(child.stdout.readline()),daemon=True);t.start()
    try:
        marker=q.get(timeout=30).strip()
        if marker!='BOUNDARY:'+phase or child.poll() is not None: raise RuntimeError('boundary not reached: '+marker)
        child.kill(); child.wait(timeout=15)
        if child.returncode==0: raise RuntimeError('unexpected normal exit')
        return {'boundary':marker,'exit_code':child.returncode,'effects_after_kill':count(p)}
    finally:
        if child.poll() is None: child.kill()
        child.communicate(timeout=15)
        t.join(timeout=2)

def retry(p,now=100):
    return subprocess.check_output([sys.executable,'-I','-B',__file__,'--worker',p,'none',str(now)],text=True,timeout=30).strip()

def run():
    rows=[]
    for i in range(1,7):
        with tempfile.TemporaryDirectory() as d:
            p=str(pathlib.Path(d)/'lab.db');setup(p)
            phases={1:['before'],2:['after'],3:['before'],4:['before'],5:['before'],6:['before','before','after']}[i]
            evidence=[kill_at(p,phase) for phase in phases]
            expected_counts=[int(x=='after') for x in phases]
            if i==5:
                with connection(p) as c:c.execute('UPDATE approval SET revoked=1')
            actual=[] if i in (1,2) else [retry(p,200 if i==4 else 100)]
            expected={1:[],2:[],3:['COMMITTED'],4:['DENY'],5:['DENY'],6:['DUPLICATE']}[i]
            effects=count(p); expected_effects=int(i in (2,3,6))
            rows.append(dict(id=f'RC{i:02}',terminations=evidence,expected_counts=expected_counts,actual=actual,expected=expected,effects=effects,expected_effects=expected_effects,passed=actual==expected and effects==expected_effects and [x['effects_after_kill'] for x in evidence]==expected_counts))
    return rows
if __name__=='__main__':
    if len(sys.argv)==5 and sys.argv[1]=='--worker': worker(sys.argv[2],sys.argv[3],int(sys.argv[4]));sys.exit(0)
    eligibility();rows=run();report=dict(scope='synthetic SQLite; actual child process kill at instrumented commit boundary; fixed report and clock; no power loss or independent authority',results=rows,passed=sum(r['passed'] for r in rows),total=len(rows));(ROOT/'M6_RECOVERY_RESULTS.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2));sys.exit(0 if all(r['passed'] for r in rows) else 1)
