"""Check the data files and scripts of the release against SHA256SUMS.txt (run from the repository root): python scripts/verify_release.py"""
import hashlib, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[1]
bad = 0; n = 0
for line in (root / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
    if not line.strip(): continue
    digest, name = line.split(None, 1); name = name.lstrip('*'); p = root / name; n += 1
    if not p.exists(): print('missing', name); bad += 1; continue
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''): h.update(chunk)
    if h.hexdigest() != digest: print('differs', name); bad += 1
print(f'{n} files checked, {bad} problems'); sys.exit(1 if bad else 0)
