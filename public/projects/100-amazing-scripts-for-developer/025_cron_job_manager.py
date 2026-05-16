import subprocess

def list_crons():
    result = subprocess.run(['crontab', '-l'], capture_output=True, text=True)
    print(result.stdout or "(no crontab)")

def add_cron(expression, command):
    result = subprocess.run(['crontab', '-l'], capture_output=True, text=True)
    current = result.stdout
    entry = f"{expression} {command}\n"
    if entry in current:
        print("Already exists.")
        return
    new_crontab = current + entry
    subprocess.run(['crontab', '-'], input=new_crontab, text=True)
    print(f"Added: {entry.strip()}")

list_crons()
# add_cron("0 * * * *", "/usr/bin/python3 /home/user/backup.py")
