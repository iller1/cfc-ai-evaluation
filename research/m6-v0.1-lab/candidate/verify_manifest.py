import hashlib, pathlib
root=pathlib.Path(__file__).resolve().parent
rows=(root/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines()
seen=set()
for row in rows:
    digest,rel=row.split('  ',1)
    p=(root/rel).resolve()
    if root not in p.parents or rel in seen or not p.is_file():raise SystemExit('Invalid manifest entry: '+rel)
    seen.add(rel)
    if hashlib.sha256(p.read_bytes()).hexdigest()!=digest:raise SystemExit('Mismatch: '+rel)
print(f'Integrity: {len(seen)}/{len(rows)} MATCH')
