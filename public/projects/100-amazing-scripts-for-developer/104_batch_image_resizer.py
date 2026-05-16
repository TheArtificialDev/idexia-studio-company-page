from PIL import Image
import os, sys

SRC  = sys.argv[1] if len(sys.argv) > 1 else './images'
DEST = sys.argv[2] if len(sys.argv) > 2 else './resized'
MAX  = int(sys.argv[3]) if len(sys.argv) > 3 else 1200

os.makedirs(DEST, exist_ok=True)
exts = ('.jpg', '.jpeg', '.png', '.webp')
for f in os.listdir(SRC):
    if not f.lower().endswith(exts): continue
    img = Image.open(os.path.join(SRC, f))
    img.thumbnail((MAX, MAX), Image.LANCZOS)
    out = os.path.join(DEST, f)
    img.save(out, optimize=True, quality=85)
    print(f"  {f}: {img.size}")
print("Done.")
