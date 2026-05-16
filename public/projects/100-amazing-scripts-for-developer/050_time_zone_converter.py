from datetime import datetime
import sys
try:
    from zoneinfo import ZoneInfo
except ImportError:
    from backports.zoneinfo import ZoneInfo

# Usage: script.py "2024-06-01 14:00" "US/Eastern" "Asia/Tokyo"
dt_str, from_tz, to_tz = sys.argv[1], sys.argv[2], sys.argv[3]
dt = datetime.strptime(dt_str, "%Y-%m-%d %H:%M")
dt = dt.replace(tzinfo=ZoneInfo(from_tz))
converted = dt.astimezone(ZoneInfo(to_tz))
print(f"{dt_str} {from_tz} = {converted.strftime('%Y-%m-%d %H:%M')} {to_tz}")
