import os, re, sys

def bulk_rename(directory, pattern, replacement, dry_run=True):
    for fname in os.listdir(directory):
        new_name = re.sub(pattern, replacement, fname)
        if new_name != fname:
            src = os.path.join(directory, fname)
            dst = os.path.join(directory, new_name)
            print(f"{'[DRY]' if dry_run else '[REN]'} {fname} → {new_name}")
            if not dry_run:
                os.rename(src, dst)

bulk_rename('.', r'(\d{4})-(\d{2})-(\d{2})', r'\3_\2_\1')
