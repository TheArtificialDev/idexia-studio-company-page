import requests, time, sys

URL     = sys.argv[1]
HEADERS = {"Authorization": f"Bearer {sys.argv[2]}"} if len(sys.argv) > 2 else {}

count = 0
while True:
    r = requests.get(URL, headers=HEADERS)
    count += 1
    print(f"  [{count:4d}] {r.status_code}", end='\r')
    if r.status_code == 429:
        print(f"\nRate limited after {count} requests")
        retry = r.headers.get('Retry-After', '?')
        limit = r.headers.get('X-RateLimit-Limit', '?')
        print(f"Retry-After: {retry}s | Limit: {limit}")
        break
    if r.status_code >= 500:
        print(f"\nServer error at request {count}: {r.status_code}")
        break
