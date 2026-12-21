from dataclasses import dataclass, field, asdict
from pathlib import Path
import json

@dataclass
class Repo:
    name: str
    stars: int = 0
    topics: list[str] = field(default_factory=list)  # 가변 기본값은 factory로

def top(repos: list[Repo], n: int = 2) -> list[str]:
    return [r.name for r in sorted(repos, key=lambda r: r.stars, reverse=True)[:n]]

repos = [Repo("httpx", 14000), Repo("pydantic", 24000, ["validation"]), Repo("pytest", 13000)]
print(top(repos))
print(f"{repos[1].name:>10} | {repos[1].stars:,}★")

out = Path("out") / "repos.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps([asdict(r) for r in repos], ensure_ascii=False), encoding="utf-8")
loaded = json.loads(out.read_text(encoding="utf-8"))
print(len(loaded), loaded[1]["topics"], out.suffix)