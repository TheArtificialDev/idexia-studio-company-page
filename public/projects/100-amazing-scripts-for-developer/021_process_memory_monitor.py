import psutil, time, sys

PROCESS = sys.argv[1] if len(sys.argv)>1 else "python"
LIMIT_MB = int(sys.argv[2]) if len(sys.argv)>2 else 500

print(f"Watching '{PROCESS}' — alert at {LIMIT_MB}MB")
while True:
    for p in psutil.process_iter(['name','pid','memory_info']):
        if PROCESS.lower() in p.info['name'].lower():
            mb = p.info['memory_info'].rss / (1024**2)
            if mb > LIMIT_MB:
                print(f"⚠️  PID {p.info['pid']} using {mb:.0f}MB!")
    time.sleep(5)
