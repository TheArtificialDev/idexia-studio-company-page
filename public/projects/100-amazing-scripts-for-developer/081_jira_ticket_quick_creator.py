import requests, sys, os

JIRA_URL   = os.environ['JIRA_URL']    # e.g. https://yourco.atlassian.net
JIRA_USER  = os.environ['JIRA_USER']
JIRA_TOKEN = os.environ['JIRA_TOKEN']
PROJECT    = sys.argv[1]               # e.g. PROJ
SUMMARY    = ' '.join(sys.argv[2:])    # e.g. "Fix login bug"

r = requests.post(
    f"{JIRA_URL}/rest/api/3/issue",
    auth=(JIRA_USER, JIRA_TOKEN),
    json={"fields": {
        "project": {"key": PROJECT},
        "summary": SUMMARY,
        "issuetype": {"name": "Task"}
    }}
)
data = r.json()
print(f"Created: {JIRA_URL}/browse/{data['key']}")
