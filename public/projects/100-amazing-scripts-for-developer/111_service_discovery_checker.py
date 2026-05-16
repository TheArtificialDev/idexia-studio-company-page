import yaml, socket, sys

config = yaml.safe_load(open(sys.argv[1]))
services = config.get('services', {})

print(f"Checking {len(services)} services...")
all_ok = True
for name, cfg in services.items():
    host = cfg.get('host', 'localhost')
    port = int(cfg.get('port', 80))
    try:
        sock = socket.create_connection((host, port), timeout=3)
        sock.close()
        print(f"  ✓ {name} ({host}:{port})")
    except Exception as e:
        print(f"  ✗ {name} ({host}:{port}) — {e}")
        all_ok = False
sys.exit(0 if all_ok else 1)
