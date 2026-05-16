import ast, os, sys

deps = {}
root = sys.argv[1] if len(sys.argv) > 1 else '.'

for dp, _, files in os.walk(root):
    for f in [f for f in files if f.endswith('.py')]:
        path = os.path.join(dp, f)
        mod  = path.replace('/', '.').replace('.py','').lstrip('.')
        try:
            tree = ast.parse(open(path).read())
        except: continue
        imports = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for a in node.names: imports.add(a.name.split('.')[0])
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports.add(node.module.split('.')[0])
        deps[mod] = imports

print("digraph deps {")
for mod, imports in deps.items():
    for imp in imports:
        if imp in deps:
            print(f'  "{mod}" -> "{imp}";')
print("}")
