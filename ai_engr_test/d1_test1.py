import json
from pathlib import Path

def load_names(path: Path) -> list[str]:
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return [item["name"] for item in data]

print(load_names(Path("out/repos.json")))
print(load_names(Path("nope.json")))