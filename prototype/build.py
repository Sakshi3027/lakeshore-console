# Inlines the real lakeshore run data into the prototype page.
import json, pathlib
root = pathlib.Path(__file__).parent
data = json.loads((root / "data.json").read_text())
html = (root / "src.html").read_text().replace("__DATA__", json.dumps(data))
out = root.parent / "docs" / "prototype" / "index.html"
out.write_text(html)
print("wrote", out)
