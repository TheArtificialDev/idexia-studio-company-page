import dns.resolver, sys

domain = sys.argv[1] if len(sys.argv) > 1 else "example.com"
RECORDS = ['A', 'MX', 'TXT', 'CNAME', 'NS']

print(f"DNS records for: {domain}")
print("=" * 50)
for rtype in RECORDS:
    try:
        answers = dns.resolver.resolve(domain, rtype)
        print(f"\n{rtype}:")
        for r in answers:
            print(f"  {r.to_text()}")
    except Exception as e:
        print(f"\n{rtype}: (none)")
