import requests, time

ENDPOINTS = [
    "https://api.myapp.com/health",
    "https://api.myapp.com/v1/status",
]

for url in ENDPOINTS:
    try:
        t0 = time.time()
        r = requests.get(url, timeout=5)
        ms = int((time.time() - t0) * 1000)
        ok = "✓" if r.ok else "✗"
        print(f"{ok} [{r.status_code}] {url} ({ms}ms)")
    except Exception as e:
        print(f"✗ [ERR] {url} — {e}")
