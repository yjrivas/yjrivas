from pathlib import Path
from urllib.request import urlopen, Request
from download_icons import ICONS, validate_svg
import hashlib
import json

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets/icons"

manifest = json.loads(
    (OUTPUT / "manifest.json").read_text(
        encoding="utf-8"
    )
)

if len(manifest) != 26:
    raise RuntimeError("Unexpected manifest size")

if {item["name"] for item in manifest} != set(ICONS):
    raise RuntimeError("Icon inventory mismatch")

passed = 0

for item in manifest:
    name = item["name"]
    local = (OUTPUT / item["file"]).read_bytes()

    validate_svg(local)

    request = Request(
        item["checked_url"],
        headers={"User-Agent": "YJR-Portfolio"}
    )

    with urlopen(request, timeout=30) as response:
        remote = response.read(500_001)

    validate_svg(remote)

    local_hash = hashlib.sha256(local).hexdigest()
    remote_hash = hashlib.sha256(remote).hexdigest()

    valid = (
        local_hash == remote_hash == item["sha256"]
        and ICONS[name] == item["checked_url"]
        and item["matches_revision"]
    )

    passed += int(valid)

    print(f"{'PASS' if valid else 'FAIL'}: {name}")

print(f"\nVerified: {passed}/{len(manifest)}")

if passed != len(manifest):
    raise SystemExit(1)

print("SUCCESS: Pinned icon integrity verified")
