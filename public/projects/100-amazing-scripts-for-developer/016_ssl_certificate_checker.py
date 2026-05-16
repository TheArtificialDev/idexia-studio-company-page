import ssl, socket
from datetime import datetime

DOMAINS = ["example.com", "myapp.io", "api.myapp.io"]
WARN_DAYS = 30

for domain in DOMAINS:
    ctx = ssl.create_default_context()
    with ctx.wrap_socket(socket.socket(), server_hostname=domain) as s:
        s.connect((domain, 443))
        cert = s.getpeercert()
    exp = datetime.strptime(cert['notAfter'], '%b %d %H:%M:%S %Y %Z')
    days = (exp - datetime.utcnow()).days
    flag = "⚠️" if days < WARN_DAYS else "✓"
    print(f"{flag} {domain}: expires in {days} days ({exp.date()})")
