import ast
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def collect_python_files(root: Path):
    return sorted([p for p in root.rglob("*.py") if "\.venv" not in str(p) and "__pycache__" not in str(p)])


def analyze_file(path: Path):
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except SyntaxError as exc:
        return {"file": str(path.relative_to(ROOT)), "errors": [f"SyntaxError: {exc}"]}

    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend([alias.name for alias in node.names])
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module or "")
    return {"file": str(path.relative_to(ROOT)), "imports": imports}


if __name__ == "__main__":
    files = collect_python_files(ROOT)
    for path in files:
        result = analyze_file(path)
        print(result["file"], "->", len(result.get("imports", [])), "imports")
