import os, sys, re

def find_replace(root, pattern, replacement, exts, dry_run=True):
    for dp, _, files in os.walk(root):
        for f in files:
            if not any(f.endswith(e) for e in exts): continue
            path = os.path.join(dp, f)
            txt  = open(path).read()
            new  = re.sub(pattern, replacement, txt)
            if new != txt:
                print(f"{'[DRY]' if dry_run else '[MOD]'} {path}")
                if not dry_run:
                    open(path, 'w').write(new)

find_replace('.', r'api\.v1', 'api.v2', ['.js','.ts','.py'], dry_run=True)
