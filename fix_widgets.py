import json
from pathlib import Path

for p in Path(".").rglob("*.ipynb"):
    nb = json.loads(p.read_text(encoding="utf-8"))
    md = nb.get("metadata", {})
    if "widgets" in md:
        md.pop("widgets", None)
        nb["metadata"] = md
        p.write_text(json.dumps(nb, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("fixed:", p)
