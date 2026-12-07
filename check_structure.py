import ast
from pathlib import Path
from radon.complexity import cc_visit

source_path = Path(__file__).parent / "schedule" / "__init__.py"
tree = ast.parse(source_path.read_text(encoding="utf-8"))

for node in tree.body:
    if isinstance(node, ast.ClassDef):
        methods = [
            item
            for item in node.body
            if isinstance(item, ast.FunctionDef)
        ]
        print(f"{node.name}: {len(methods)} metodų")

print("\nWMC — metodų ciklomatinių sudėtingumų suma:")

for block in cc_visit(source_path.read_text(encoding="utf-8")):
    if hasattr(block, "methods"):
        wmc = sum(method.complexity for method in block.methods)
        print(f"{block.name}: WMC = {wmc}")