import ast, sys

class ComplexityVisitor(ast.NodeVisitor):
    def __init__(self):
        self.results = []
    def visit_FunctionDef(self, node):
        complexity = 1 + sum(
            isinstance(n, (ast.If, ast.For, ast.While, ast.ExceptHandler,
                           ast.With, ast.Assert, ast.BoolOp))
            for n in ast.walk(node)
        )
        self.results.append((node.name, node.lineno, complexity))
        self.generic_visit(node)

src = open(sys.argv[1]).read()
tree = ast.parse(src)
visitor = ComplexityVisitor()
visitor.visit(tree)
for name, line, cc in sorted(visitor.results, key=lambda x: -x[2]):
    flag = "⚠️ " if cc > 10 else "  "
    print(f"{flag} line {line:4d} | CC={cc:2d} | {name}")
