import re, sys
from collections import defaultdict

log_file = sys.argv[1]
queries = defaultdict(list)

with open(log_file) as f:
    content = f.read()

blocks = re.split(r'# Time:', content)[1:]
for block in blocks:
    time_m = re.search(r'Query_time: ([\d.]+)', block)
    query_m = re.search(r'(?ms)(SELECT|INSERT|UPDATE|DELETE).+?;', block)
    if time_m and query_m:
        t = float(time_m.group(1))
        q = query_m.group(0)[:80]
        queries[q].append(t)

for q, times in sorted(queries.items(), key=lambda x: -max(x[1]))[:10]:
    print(f"Max: {max(times):.2f}s | Avg: {sum(times)/len(times):.2f}s\n  {q}\n")
