"""Local-only regression: uses synthetic files, no host-sensitive files."""
import http.client
import json
from pathlib import Path
import shutil
import tempfile
import threading
from contextlib import contextmanager
from http.server import ThreadingHTTPServer

import server

@contextmanager
def http_server():
    with ThreadingHTTPServer(('127.0.0.1', 0), server.Handler) as http:
        worker = threading.Thread(target=http.serve_forever, daemon=True)
        worker.start()
        try:
            yield http.server_address[1]
        finally:
            http.shutdown()
            worker.join(timeout=5)

def request(port, method, path, body=None):
    conn = http.client.HTTPConnection('127.0.0.1', port, timeout=30)
    try:
        headers={'Content-Type': 'application/json'} if body is not None else {}
        conn.request(method, path, body=body, headers=headers)
        r=conn.getresponse()
        return r.status, r.read()
    finally:
        conn.close()

def main():
    root = server.ROOT
    results = []
    server.Handler.log_message = lambda self, *args: None
    def check(name, passed):
        results.append({'test':name, 'pass':bool(passed)})

    # Validate actual browser-facing routes and one live HTTP replay.
    with http_server() as port:
        for method in ('GET','HEAD'):
            code, body=request(port,method,'/')
            check(method+' index',code==200 and (body==(root/'index.html').read_bytes() if method=='GET' else body==b''))
        for path, rel in server.STATIC_FILES.items():
            if rel=='index.html': continue
            code,body=request(port,'GET',path)
            check('GET '+rel,code==200 and body==(root/rel).read_bytes())
        for path in ('/api/status','/api/cases','/api/custom/schema'):
            code,body=request(port,'GET',path)
            try: valid=isinstance(json.loads(body),(list,dict))
            except (ValueError,UnicodeError): valid=False
            check(path,code==200 and valid)
        case=server.CONFIG['cases'][0]['id']
        code,body=request(port,'POST','/api/run/'+case)
        result=json.loads(body)
        check('live HTTP replay', code==200 and result.get('replay_matches_reference') is True and result.get('result',{}).get('engine_sha256')==server.EXPECTED_ENGINE)

    # Negative tests on a disposable root, with an adjacent synthetic canary.
    with tempfile.TemporaryDirectory(prefix='cfc_http_test_') as tmp:
        outside=Path(tmp)/'outside_canary.txt'
        canary=b'CFC_SYNTHETIC_TEST_CANARY_NO_PRIVATE_DATA'
        outside.write_bytes(canary)
        fixture=Path(tmp)/'demo'
        fixture.mkdir()
        for rel in set(server.STATIC_FILES.values()):
            dest=fixture/rel
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(root/rel,dest)
        (fixture/'private_canary.txt').write_bytes(canary)
        server.ROOT=fixture.resolve()
        try:
            with http_server() as port:
                denied=['/../outside_canary.txt','/%2e%2e/outside_canary.txt',
                        '/..%2foutside_canary.txt','/%252e%252e/outside_canary.txt',
                        '/..\\outside_canary.txt','/%2e%2e%5coutside_canary.txt',
                        '/private_canary.txt','/cases/','/server.py','/runtime/']
                for method in ('GET','HEAD'):
                    for path in denied:
                        code,body=request(port,method,path)
                        check(method+' deny '+path,code==404 and canary not in body)
                # A configured file redirected outside ROOT must fail closed.
                # Simulate the condition without changing any distributed file.
                path=next(k for k,v in server.STATIC_FILES.items() if v!='index.html')
                dest=fixture/server.STATIC_FILES[path]
                dest.unlink()
                try:
                    dest.symlink_to(outside)
                except (OSError,NotImplementedError):
                    results.append({'test':'outside-root symlink','skip':'symlinks unavailable'})
                else:
                    for method in ('GET','HEAD'):
                        code,body=request(port,method,path)
                        check(method+' deny outside-root symlink',code==404 and canary not in body)
        finally:
            server.ROOT=root
    failures=[r for r in results if r.get('pass') is False]
    print(json.dumps({'status':'FAIL' if failures else 'PASS',
                      'passed':sum(r.get('pass') is True for r in results),
                      'skipped':sum('skip' in r for r in results),
                      'failed':len(failures),'results':results},indent=2))
    return int(bool(failures))

if __name__=='__main__':
    raise SystemExit(main())
