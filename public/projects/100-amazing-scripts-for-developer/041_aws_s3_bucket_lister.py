import boto3
from datetime import timezone

s3 = boto3.client('s3')
buckets = s3.list_buckets()['Buckets']

for b in buckets:
    name = b['Name']
    region = s3.get_bucket_location(Bucket=name)['LocationConstraint'] or 'us-east-1'
    paginator = s3.get_paginator('list_objects_v2')
    size = sum(
        obj['Size']
        for page in paginator.paginate(Bucket=name)
        for obj in page.get('Contents', [])
    )
    print(f"{name:<40} {region:<15} {size/1e6:>8.1f} MB")
