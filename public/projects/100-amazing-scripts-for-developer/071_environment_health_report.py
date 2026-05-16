import sys, os, shutil, socket, pkg_resources

print("=== Environment Health Report ===")
print(f"Python: {sys.version.split()[0]}")
print(f"Platform: {sys.platform}")

total, used, free = shutil.disk_usage("/")
print(f"Disk: {free//2**30}GB free of {total//2**30}GB")

try:
    socket.create_connection(("8.8.8.8", 53), timeout=3)
    print("Network: ✓ Connected")
except:
    print("Network: ✗ No connection")

required = ['requests', 'boto3', 'psutil']
for pkg in required:
    try:
        v = pkg_resources.get_distribution(pkg).version
        print(f"  {pkg}: {v} ✓")
    except:
        print(f"  {pkg}: ✗ NOT INSTALLED")
