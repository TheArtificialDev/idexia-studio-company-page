import requests, json, sys

ENV1_URL = sys.argv[1]  # e.g. https://staging.api.com/users/1
ENV2_URL = sys.argv[2]  # e.g. https://prod.api.com/users/1

def get_keys(url, prefix=""):
    data = requests.get(url).json()
    keys = set()
    def flatten(d, p=""):
        for k, v in (d.items() if isinstance(d, dict) else {}):
            full = f"{p}.{k}" if p else k
            keys.add(full)
            if isinstance(v, dict): flatten(v, full)
    flatten(data)
    return keys

k1 = get_keys(ENV1_URL)
k2 = get_keys(ENV2_URL)
only1 = k1 - k2
only2 = k2 - k1
if only1: print(f"Only in ENV1: {only1}")
if only2: print(f"Only in ENV2: {only2}")
if not only1 and not only2: print("Schemas match ✓")
