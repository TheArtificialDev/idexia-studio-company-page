import asyncio, aiohttp, time, statistics, sys

URL = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"
N   = int(sys.argv[2]) if len(sys.argv) > 2 else 100

async def request(session):
    t = time.perf_counter()
    try:
        async with session.get(URL) as r:
            await r.read()
            return time.perf_counter() - t, r.status
    except:
        return None, 0

async def main():
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(*[request(session) for _ in range(N)])
    times = [t*1000 for t,s in results if t and s < 500]
    errs  = N - len(times)
    times.sort()
    p = lambda pct: times[int(len(times)*pct/100)-1]
    print(f"N={N} | Errors={errs} | p50={p(50):.0f}ms | p95={p(95):.0f}ms | p99={p(99):.0f}ms")

asyncio.run(main())
