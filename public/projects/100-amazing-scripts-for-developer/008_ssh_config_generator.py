import yaml, os

hosts = yaml.safe_load(open('hosts.yaml'))
config_lines = []
for host in hosts:
    config_lines += [
        f"Host {host['alias']}",
        f"  HostName {host['ip']}",
        f"  User {host.get('user', 'ubuntu')}",
        f"  IdentityFile {host.get('key', '~/.ssh/id_rsa')}",
        ""
    ]

with open(os.path.expanduser('~/.ssh/config'), 'a') as f:
    f.write('\n'.join(config_lines))
print("SSH config updated.")
