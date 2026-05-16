import redis

r = redis.Redis(host='localhost', port=6379, decode_responses=True)
keys = r.keys('*')
results = []
for key in keys:
    try:
        mem = r.memory_usage(key) or 0
        ttl = r.ttl(key)
        results.append((key, r.type(key), mem, ttl))
    except: pass

results.sort(key=lambda x: -x[2])
print(f"{'Key':<40} {'Type':<10} {'Bytes':>8} {'TTL':>8}")
print("-" * 70)
for key, ktype, mem, ttl in results[:50]:
    ttl_s = f"{ttl}s" if ttl >= 0 else "∞"
    print(f"{key[:38]:<40} {ktype:<10} {mem:>8} {ttl_s:>8}")
