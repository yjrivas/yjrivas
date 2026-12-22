from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent

FILES = {
    "README.md": {
        "lang": "en",
        "heading": "## International professional experience",
        "alt": (
            "International professional experience: "
            "Venezuela, United States, Guatemala, "
            "Costa Rica, Colombia and Peru."
        ),
    },
    "README.es.md": {
        "lang": "es",
        "heading": "## Experiencia profesional internacional",
        "alt": (
            "Experiencia profesional internacional: "
            "Venezuela, Estados Unidos, Guatemala, "
            "Costa Rica, Colombia y Peru."
        ),
    },
}

START = "<!-- international-diagram:start -->"
END = "<!-- international-diagram:end -->"

updates = {}

for filename, config in FILES.items():
    lang = config["lang"]
    heading = config["heading"]
    alt = config["alt"]

    for theme in ("dark", "light"):
        asset = (
            ROOT / "assets" / "diagrams"
            / f"international-{lang}-{theme}.svg"
        )

        if not asset.is_file():
            raise SystemExit(f"ERROR: Missing {asset.name}")

        ET.parse(asset)

    path = ROOT / filename
    content = path.read_text(encoding="utf-8")

    pattern = re.escape(START) + r".*?" + re.escape(END)

    content = re.sub(
        pattern, "", content, flags=re.DOTALL
    )

    heading_pattern = (
        r"^" + re.escape(heading) + r"[ \t]*$"
    )

    matches = list(
        re.finditer(heading_pattern, content, re.MULTILINE)
    )

    if len(matches) != 1:
        raise SystemExit(
            f"ERROR: Heading not uniquely found in {filename}"
        )

    block = f'''
{START}
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/diagrams/international-{lang}-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/diagrams/international-{lang}-light.svg">
    <img alt="{alt}" src="./assets/diagrams/international-{lang}-light.svg" width="100%">
  </picture>
</div>
{END}
'''.strip()

    position = matches[0].end()

    updates[path] = (
        content[:position]
        + "\n\n"
        + block
        + "\n\n"
        + content[position:].lstrip("\n")
    )

for path, content in updates.items():
    path.write_text(content, encoding="utf-8")
    print(f"PASS: {path.name} updated")

print("SUCCESS: International diagrams integrated.")
