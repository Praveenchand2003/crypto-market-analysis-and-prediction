import json
from pathlib import Path
import sys

notebooks = sorted(
    path for path in Path(".").rglob("*.ipynb")
    if ".ipynb_checkpoints" not in path.parts
)

if not notebooks:
    raise SystemExit("No Jupyter notebooks found.")

errors = []
for notebook in notebooks:
    try:
        data = json.loads(notebook.read_text(encoding="utf-8"))
        cells = data.get("cells", [])
        for index, cell in enumerate(cells):
            if cell.get("cell_type") != "code":
                continue
            source = cell.get("source", "")
            if isinstance(source, list):
                source = "".join(source)
            try:
                compile(source, f"{notebook}:cell-{index}", "exec")
            except SyntaxError as exc:
                errors.append(
                    f"{notebook}, cell {index}, line {exc.lineno}: {exc.msg}"
                )
    except Exception as exc:
        errors.append(f"{notebook}: could not read notebook: {exc}")

if errors:
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)

print(f"Validated notebook JSON and Python syntax in {len(notebooks)} notebook(s).")
