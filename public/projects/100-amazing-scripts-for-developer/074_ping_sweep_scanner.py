import subprocess, socket
from concurrent.futures import ThreadPoolExecutor

SUBNET = "192.168.1"

def ping(ip):
    result = subprocess.run(
        ['ping', '-c', '1', '-W', '1', ip],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )
    if result.returncode == 0:
        try:
            host = socket.gethostbyaddr(ip)[0]
        except:
            host = "unknown"
        return ip, host
    return None

with ThreadPoolExecutor(max_workers=50) as ex:
    results = ex.map(ping, [f"{SUBNET}.{i}" for i in range(1, 255)])

for r in filter(None, results):
    print(f"{r[0]:<18} {r[1]}")
