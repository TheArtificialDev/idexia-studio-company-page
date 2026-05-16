import boto3, sys, time
from datetime import datetime

logs  = boto3.client('logs')
group = sys.argv[1]
mins  = int(sys.argv[2]) if len(sys.argv) > 2 else 15
since = int((time.time() - mins * 60) * 1000)

streams = logs.describe_log_streams(
    logGroupName=group, orderBy='LastEventTime', descending=True, limit=3
)['logStreams']

for stream in streams:
    events = logs.get_log_events(
        logGroupName=group,
        logStreamName=stream['logStreamName'],
        startTime=since, limit=50
    )['events']
    for e in events:
        ts = datetime.fromtimestamp(e['timestamp']/1000).strftime('%H:%M:%S')
        print(f"{ts} {e['message'].rstrip()}")
