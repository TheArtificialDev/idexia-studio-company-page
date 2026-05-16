import pyautogui, time, os
from datetime import datetime

INTERVAL = 5 * 60  # seconds
OUTPUT = os.path.expanduser("~/Screenshots/auto")
os.makedirs(OUTPUT, exist_ok=True)

print(f"Capturing every {INTERVAL//60} min. Ctrl+C to stop.")
while True:
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = f"{OUTPUT}/{ts}.png"
    pyautogui.screenshot(path)
    print(f"Saved: {path}")
    time.sleep(INTERVAL)
