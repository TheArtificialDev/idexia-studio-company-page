import os, hashlib
from collections import defaultdict

def file_hash(path):
    h = hashlib.md5()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()

def find_dupes(root='.'):
    hashes = defaultdict(list)
    for dp, _, files in os.walk(root):
        for f in files:
            path = os.path.join(dp, f)
            hashes[file_hash(path)].append(path)
    for h, paths in hashes.items():
        if len(paths) > 1:
            print(f"Duplicate ({h[:8]}):")
            for p in paths: print(f"  {p}")

find_dupes('.')
