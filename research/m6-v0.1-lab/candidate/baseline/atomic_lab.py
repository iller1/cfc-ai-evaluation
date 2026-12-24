"""Synthetic counter only. No external execution or production authority."""
import sqlite3, tempfile, json, hashlib, pathlib, concurrent.futures
from datetime import datetime, timezone
from contextlib import contextmanager, closing

@contextmanager
def connection(*args, **kwargs):
    with closing(sqlite3.connect(*args, **kwargs)) as c:
        with c:
            yield c

def setup(path):
    with connection(path) as c:
        c.executescript('CREATE TABLE approval(id TEXT PRIMARY KEY, intent TEXT, payload TEXT, expiry INTEGER, revoked INTEGER); CREATE TABLE effects(intent TEXT PRIMARY KEY, nonce TEXT UNIQUE, approval TEXT UNIQUE);')
        c.execute('INSERT INTO approval VALUES(?,?,?,?,0)', ('A1','I1','synthetic payload',200))

def commit(path, eligible, approval, intent, nonce, payload, now, fault=None):
    # eligible is a test harness input, NOT a trusted production receipt.
    with connection(path, timeout=10) as c:
        c.execute('BEGIN IMMEDIATE')
        a=c.execute('SELECT intent,payload,expiry,revoked FROM approval WHERE id=?',(approval,)).fetchone()
        if eligible != 'ELIGIBLE_FOR_ATOMIC_GATE_ONLY' or not a or a[:2] != (intent,payload) or now>=a[2] or a[3]: return 'DENY'
        if c.execute('SELECT 1 FROM effects WHERE intent=? OR nonce=? OR approval=?',(intent,nonce,approval)).fetchone(): return 'DUPLICATE'
        c.execute('INSERT INTO effects VALUES(?,?,?)',(intent,nonce,approval))
        if fault=='before': raise RuntimeError('synthetic interruption before commit')
        c.commit()
        if fault=='after': raise RuntimeError('synthetic interruption after commit')
        return 'COMMITTED'

def run(eligible):
    assert eligible=='ELIGIBLE_FOR_ATOMIC_GATE_ONLY', 'Authorization Core positive fixture required'
    rows=[]
    for i in range(1,11):
        with tempfile.TemporaryDirectory() as d:
            p=str(pathlib.Path(d)/'lab.db'); setup(p)
            def call(**kw):
                args=dict(eligible=eligible,approval='A1',intent='I1',nonce='N1',payload='synthetic payload',now=100);args.update(kw);return commit(p,**args)
            if i==1: actual=[call()]; expected=['COMMITTED']; count=1
            elif i==2: actual=[call(approval='missing')];expected=['DENY'];count=0
            elif i in (3,4): actual=[call(),call(nonce='N1' if i==3 else 'N2')];expected=['COMMITTED','DUPLICATE'];count=1
            elif i==5: actual=[call(payload='changed')];expected=['DENY'];count=0
            elif i==6:
                with concurrent.futures.ThreadPoolExecutor(2) as pool: actual=sorted(pool.map(lambda _:call(),range(2)))
                expected=['COMMITTED','DUPLICATE'];count=1
            elif i in (7,8):
                actual=[]
                try: call(fault='before' if i==7 else 'after')
                except RuntimeError: actual.append('INTERRUPTED')
                if i==8: actual.append(call())
                expected=['INTERRUPTED'] if i==7 else ['INTERRUPTED','DUPLICATE'];count=0 if i==7 else 1
            elif i==9:
                with connection(p) as c:c.execute('UPDATE approval SET revoked=1')
                actual=[call()];expected=['DENY'];count=0
            else: actual=[call(now=200)];expected=['DENY'];count=0
            with connection(p) as c: observed=c.execute('SELECT COUNT(*) FROM effects').fetchone()[0]
            rows.append(dict(id=f'AT{i:02}',actual=actual,expected=expected,effects=observed,expected_effects=count,passed=actual==expected and observed==count))
    return rows
if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser();a.add_argument('--eligibility',required=True);a.add_argument('--report',required=True);args=a.parse_args()
    rows=run(args.eligibility); report=dict(scope='synthetic SQLite model; eligibility supplied by harness; exception faults only',results=rows,passed=sum(r['passed'] for r in rows),total=len(rows));pathlib.Path(args.report).write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2));raise SystemExit(0 if all(r['passed'] for r in rows) else 1)
