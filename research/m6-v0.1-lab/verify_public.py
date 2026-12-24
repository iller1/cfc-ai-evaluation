"""Integrity and reported-count checks only. Does not rerun Windows."""
import hashlib,json,pathlib
root=pathlib.Path(__file__).resolve().parent
def verify(base):
 rows=[line.split('  ',1) for line in (base/'SHA256SUMS.txt').read_text().splitlines()]
 expected={n:h for h,n in rows}
 if len(expected)!=len(rows):raise SystemExit('DUPLICATE MANIFEST PATH')
 actual={p.relative_to(base).as_posix() for p in base.rglob('*') if p.is_file()}-{'SHA256SUMS.txt'}
 if actual!=set(expected): raise SystemExit('INVENTORY MISMATCH')
 for n,h in expected.items():
  p=base/n
  if base not in p.resolve().parents or p.is_symlink() or hashlib.sha256(p.read_bytes()).hexdigest()!=h:raise SystemExit('HASH MISMATCH '+n)
 return len(expected)
print('public manifest',verify(root),'MATCH')
print('candidate derivative manifest',verify(root/'candidate'),'MATCH')
p=json.loads((root/'PUBLIC_PROVENANCE.json').read_text())
for n,h in p['unchanged_candidate_payload_hashes'].items():
 if hashlib.sha256((root/'candidate'/n).read_bytes()).hexdigest()!=h:raise SystemExit('SOURCE IDENTITY MISMATCH')
groups={'native':22,'AC':10,'BRIDGE':10,'IR':8,'RECOVERY':6,'ATOMIC':10}
for group,n in groups.items():
 f='M6_NATIVE_E2E_RESULTS.json' if group=='native' else group+'_CONSOLE_DERIVED.json'
 r=json.loads((root/'windows_evidence'/f).read_text(encoding='utf-8-sig'))
 if r['passed']!=n or r['total']!=n or len(r['results'])!=n:raise SystemExit('COUNT MISMATCH '+group)
 if any(x.get('passed') is not True or x['actual']!=x['expected'] or ('expected_effects' in x and x.get('effects')!=x['expected_effects']) for x in r['results']): raise SystemExit('ROW MISMATCH '+group)
print('received reported counts:',sum(groups.values()),'/',sum(groups.values()),'; operator evidence, not new native run')
