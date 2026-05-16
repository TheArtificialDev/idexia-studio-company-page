import requests, time, subprocess

URLS = ["https://myapp.com", "https://api.myapp.com/health"]
status = {u: True for u in URLS}

def notify(msg):
    subprocess.run(['notify-send', 'Uptime Monitor', msg])

while True:
    for url in URLS:
        try:
            r = requests.get(url, timeout=5)
            up = r.ok
        except:
            up = False
        if status[url] and not up:
            notify(f"DOWN: {url}")
            print(f"[DOWN] {url}")
        elif not status[url] and up:
            notify(f"UP: {url}")
            print(f"[UP]   {url}")
        status[url] = up
    time.sleep(60)
