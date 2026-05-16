#!/bin/bash
# Check ngrok
if pgrep ngrok > /dev/null; then
  URL=$(curl -s http://localhost:4040/api/tunnels | python3 -c "import sys,json; print(json.load(sys.stdin)['tunnels'][0]['public_url'])")
  echo "ngrok tunnel: $URL"
  open "$URL" 2>/dev/null || xdg-open "$URL" 2>/dev/null
elif pgrep cloudflared > /dev/null; then
  echo "cloudflared is running."
  journalctl -u cloudflared --no-pager -n 5 | grep -oP 'https://[^ ]+' | head -1
else
  echo "No tunnel running."
fi
