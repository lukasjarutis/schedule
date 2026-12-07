import ast
from pathlib import Path

from cognitive_complexity.api import get_cognitive_complexity

source = Path("schedule/__init__.py").read_text(encoding="utf-8")
tree = ast.parse(source)

for node in tree.body:
    if isinstance(node, ast.ClassDef) and node.name == "Scheduler":
        for method in node.body:
            if isinstance(method, ast.FunctionDef) and method.name == "run_pending":
                result = get_cognitive_complexity(method)
                print(f"Scheduler.run_pending: {result}")