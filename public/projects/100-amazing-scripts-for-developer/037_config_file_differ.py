import json, sys

def flatten(d, prefix=''):
    out = {}
    for k, v in d.items():
        key = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict): out.update(flatten(v, key))
        else: out[key] = v
    return out

a = flatten(json.load(open(sys.argv[1])))
b = flatten(json.load(open(sys.argv[2])))

all_keys = set(a) | set(b)
for key in sorted(all_keys):
    va, vb = a.get(key, '<missing>'), b.get(key, '<missing>')
    if va != vb:
        print(f"  {key}:")
        print(f"    - {va}")
        print(f"    + {vb}")
