"""Create a standalone, offline prototype using the bundled workspace."""
import argparse
import html
import json
from pathlib import Path

assets = Path(__file__).resolve().parent.parent / "assets"
parser = argparse.ArgumentParser()
parser.add_argument("--items", type=Path)
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--title", default="Release Desk")
args = parser.parse_args()
rows = [
    dict(name="Production", group="API", detail="The readiness probe timed out after 30s."),
    dict(name="Staging", group="API", detail="All 18 checks passed."),
    dict(name="Preview", group="Web", detail="Review the updated navigation."),
]
if args.items:
    rows = json.loads(args.items.read_text(encoding="utf-8"))
if not isinstance(rows, list) or not all(
    isinstance(row, dict) and all(isinstance(row.get(k), str) for k in ("name", "group", "detail"))
    for row in rows
):
    parser.error("Expected an array of objects with name, group and detail strings")
doc = (assets / "workspace.html").read_text(encoding="utf-8")
doc = doc.replace("/*TOKENS*/", (assets / "tokens.css").read_text(encoding="utf-8"))
doc = doc.replace("__TITLE__", html.escape(args.title).replace("_", "&#95;"))
data = [{k: row[k] for k in ("name", "group", "detail")} for row in rows]
doc = doc.replace("__DATA__", json.dumps(data).replace("<", r"\u003c"))
with args.output.open("x", encoding="utf-8") as out:
    out.write(doc)
