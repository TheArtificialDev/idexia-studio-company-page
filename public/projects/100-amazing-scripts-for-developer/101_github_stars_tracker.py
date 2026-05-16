import requests, os

TOKEN = os.environ.get('GITHUB_TOKEN')
USER  = os.environ.get('GITHUB_USER')

r = requests.get(
    f"https://api.github.com/users/{USER}/repos",
    headers={"Authorization": f"token {TOKEN}"},
    params={"per_page": 50, "sort": "updated"}
)
repos = sorted(r.json(), key=lambda x: x.get('stargazers_count', 0), reverse=True)
print(f"{'Repository':<40} {'Stars':>6} {'Forks':>6} {'Issues':>7}")
print("-" * 62)
for repo in repos[:20]:
    print(f"{repo['name']:<40} {repo['stargazers_count']:>6} {repo['forks_count']:>6} {repo['open_issues_count']:>7}")
