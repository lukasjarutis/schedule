import ast
from pathlib import Path

from cognitive_complexity.api import get_cognitive_complexity

source_path = Path(__file__).parent / "schedule" / "__init__.py"
source = source_path.read_text(encoding="utf-8")
tree = ast.parse(source)

for node in tree.body:
    if isinstance(node, ast.ClassDef) and node.name == "Job":
        for method in node.body:
            if isinstance(method, ast.FunctionDef) and method.name == "_parse_at_time":
                result = get_cognitive_complexity(method)
                print(f"Job._parse_at_time kognityvinis sudėtingumas: {result}")