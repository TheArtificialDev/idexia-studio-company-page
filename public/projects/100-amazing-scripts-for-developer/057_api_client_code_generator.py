import yaml, sys

spec = yaml.safe_load(open(sys.argv[1]))
base = spec.get('servers',[{}])[0].get('url','http://localhost')
code = ["import requests", f"BASE = '{base}'", ""]

for path, methods in spec.get('paths', {}).items():
    for method, details in methods.items():
        op = details.get('operationId', f"{method}_{path.replace('/','_')}")
        params = [p['name'] for p in details.get('parameters',[]) if p.get('required')]
        fn_args = ', '.join(params) if params else ''
        code += [
            f"def {op}({fn_args}):",
            f"    return requests.{method}(BASE + f'{path}').json()",
            ""
        ]
print('\n'.join(code))
