# pip install fonttools
import glob, re
from fonttools import subset

texts = set()
for f in glob.glob('src/**/*.html', recursive=True) + glob.glob('src/**/*.jsx', recursive=True):
    texts.update(open(f, errors='ignore').read())

chars = ''.join(sorted(texts))
print(f"Subsetting to {len(chars)} unique characters")

options = subset.Options()
options.text = chars
options.layout_features = ['kern', 'liga']

font = subset.load_font('fonts/MyFont.woff2', options)
subset.save_font(font, 'fonts/MyFont.subset.woff2', options)
print("Done: fonts/MyFont.subset.woff2")
