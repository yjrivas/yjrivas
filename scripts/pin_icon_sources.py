from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
path = ROOT / "scripts" / "download_icons.py"

manifest = json.loads(
    (ROOT / "assets/icons/manifest.json").read_text(
        encoding="utf-8"
    )
)

if len(manifest) != 26:
    raise RuntimeError("Unexpected icon count")

if not all(item["matches_revision"] for item in manifest):
    raise RuntimeError("Unverified icon detected")

revisions = {
    item["repository"]: item["checked_revision"]
    for item in manifest
}

source = path.read_text(encoding="utf-8")

for repo, branch in (
    ("devicons/devicon", "master"),
    ("simple-icons/simple-icons", "develop"),
):
    old = f"{repo}/{branch}/icons"
    new = f"{repo}/{revisions[repo]}/icons"

    if old in source:
        source = source.replace(old, new)
        print(f"PASS: {repo} pinned")
    elif new in source:
        print(f"SKIP: {repo} already pinned")
    else:
        raise RuntimeError(f"Source not found: {repo}")

compile(source, str(path), "exec")
path.write_text(source, encoding="utf-8")

print("SUCCESS: Icon sources pinned")
