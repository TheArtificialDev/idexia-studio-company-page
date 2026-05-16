import json, sys

PRICING = {
    'aws_instance': {'t3.micro': 8.5, 't3.small': 17, 't3.medium': 33},
    'aws_db_instance': {'db.t3.micro': 15, 'db.t3.small': 30},
    'aws_s3_bucket': 0.5,
}

plan = json.load(open(sys.argv[1]))
total = 0
for change in plan.get('resource_changes', []):
    rtype = change['type']
    after = change.get('change', {}).get('after', {})
    if rtype == 'aws_instance':
        itype = after.get('instance_type', 't3.micro')
        cost = PRICING['aws_instance'].get(itype, 20)
        print(f"  EC2 {itype}: ${cost:.2f}/mo")
        total += cost
    elif rtype == 'aws_s3_bucket':
        cost = 0.5
        print(f"  S3 bucket: ${cost:.2f}/mo")
        total += cost
print(f"\nEstimated total: ${total:.2f}/mo")
