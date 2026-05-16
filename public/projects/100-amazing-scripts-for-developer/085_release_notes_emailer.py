import requests, smtplib, os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

TOKEN = os.environ['GITHUB_TOKEN']
REPO  = os.environ['GITHUB_REPO']  # owner/repo

r = requests.get(
    f"https://api.github.com/repos/{REPO}/releases/latest",
    headers={"Authorization": f"token {TOKEN}"}
)
release = r.json()

msg = MIMEMultipart()
msg['Subject'] = f"Release {release['tag_name']}: {release['name']}"
msg['From']    = os.environ['EMAIL_FROM']
msg['To']      = os.environ['EMAIL_TO']
msg.attach(MIMEText(f"<h2>{release['name']}</h2><pre>{release['body']}</pre>", 'html'))

with smtplib.SMTP_SSL('smtp.gmail.com', 465) as s:
    s.login(os.environ['EMAIL_FROM'], os.environ['EMAIL_PASS'])
    s.send_message(msg)
print(f"Release notes for {release['tag_name']} sent.")
