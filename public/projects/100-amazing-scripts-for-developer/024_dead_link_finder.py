import os, re, requests

def find_links(root):
    links = []
    for dp, _, files in os.walk(root):
        for f in files:
            if f.endswith(('.html', '.md')):
                path = os.path.join(dp, f)
                txt = open(path).read()
                for url in re.findall(r'https?://[^\s"'<>]+', txt):
                    links.append((path, url))
    return links

for file, url in find_links('.'):
    try:
        r = requests.head(url, timeout=5, allow_redirects=True)
        if r.status_code >= 400:
            print(f"[{r.status_code}] {url} in {file}")
    except:
        print(f"[ERR] {url} in {file}")
