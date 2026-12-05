import hashlib, sys
from pathlib import Path

seen = {}
root = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
for f in root.rglob('*'):
    if not f.is_file() or f.stat().st_size > 4_000_000:
        continue
    h = hashlib.sha1(f.read_bytes()).hexdigest()[:12]
    seen.setdefault(h, []).append(str(f))
for h, paths in seen.items():
    if len(paths) > 1:
        print(h, *paths)
