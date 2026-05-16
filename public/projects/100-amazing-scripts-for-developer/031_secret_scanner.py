import re, os, sys

PATTERNS = {
    'AWS Key':        r'AKIA[0-9A-Z]{16}',
    'GitHub Token': r'ghp_[a-zA-Z0-9]{36}',
    'Generic Secret': r'(?i)(secret|password|api_key)\s*=\s*["'][^"']{8,}["']',
    'Private Key':  r'-----BEGIN (RSA |EC )?PRIVATE KEY-----',
}

root = sys.argv[1] if len(sys.argv) > 1 else '.'
for dp, _, files in os.walk(root):
    if '.git' in dp: continue
    for f in files:
        if f.endswith(('.py','.js','.ts','.env','.yml')):
            path = os.path.join(dp, f)
            txt = open(path, errors='ignore').read()
            for name, pattern in PATTERNS.items():
                if re.search(pattern, txt):
                    print(f"[!] {name} in {path}")
