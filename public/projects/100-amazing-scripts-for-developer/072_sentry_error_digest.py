import requests, os

TOKEN = os.environ['SENTRY_TOKEN']
ORG   = os.environ['SENTRY_ORG']
PROJ  = os.environ['SENTRY_PROJECT']

resp = requests.get(
    f"https://sentry.io/api/0/projects/{ORG}/{PROJ}/issues/",
    headers={"Authorization": f"Bearer {TOKEN}"},
    params={"is": "unresolved", "query": "is:unresolved", "limit": 10}
)
issues = resp.json()
print(f"Top {len(issues)} unresolved issues:")
for i in issues:
    print(f"  [{i['count']:>6}x] {i['title'][:70]}")
