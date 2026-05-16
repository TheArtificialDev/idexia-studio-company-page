import boto3, requests, os
from datetime import date

ce = boto3.client('ce', region_name='us-east-1')
today = date.today()
start = today.replace(day=1).isoformat()
end   = today.isoformat()

resp = ce.get_cost_and_usage(
    TimePeriod={'Start': start, 'End': end},
    Granularity='MONTHLY',
    Metrics=['UnblendedCost']
)
cost = float(resp['ResultsByTime'][0]['Total']['UnblendedCost']['Amount'])
budget = float(os.environ.get('BUDGET', 100))

msg = f"AWS cost this month: ${cost:.2f} / ${budget:.2f} budget"
if cost > budget * 0.8:
    msg = f"⚠️  {msg}"
    requests.post(os.environ['SLACK_WEBHOOK'], json={'text': msg})
print(msg)
