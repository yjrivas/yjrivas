from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FILES = {
    "README.md": {
        "lang": "en",
        "start": "## Professional journey",
        "end": "## Academic background",
        "alt": "Professional evolution from hospitality to technology",
        "summary": "View professional journey as text",
    },
    "README.es.md": {
        "lang": "es",
        "start": "## Trayectoria profesional",
        "end": "## Formación académica",
        "alt": "Evolución profesional desde la hotelería hasta la tecnología",
        "summary": "Ver trayectoria profesional en texto",
    },
}

updates = {}

for filename, config in FILES.items():
    path = ROOT / filename
    text = path.read_text(encoding="utf-8")
    lang = config["lang"]

    reference = f"career-{lang}-dark.svg"

    if reference in text:
        print(f"SKIP: {filename} already updated")
        continue

    start = text.index(config["start"])
    end = text.index(config["end"], start)

    original = text[start:end]
    table = original.split("\n", 1)[1].strip()

    for theme in ("dark", "light"):
        asset = ROOT / "assets" / "diagrams" / (
            f"career-{lang}-{theme}.svg"
        )

        if not asset.is_file():
            raise FileNotFoundError(asset)

    section = f'''{config["start"]}

<picture>
  <source media="(prefers-color-scheme: dark)"
    srcset="./assets/diagrams/career-{lang}-dark.svg">
  <source media="(prefers-color-scheme: light)"
    srcset="./assets/diagrams/career-{lang}-light.svg">
  <img alt="{config['alt']}"
    src="./assets/diagrams/career-{lang}-light.svg"
    width="100%">
</picture>

<details>
<summary>{config["summary"]}</summary>

{table}

</details>

'''

    updates[path] = text[:start] + section + text[end:]

for path, text in updates.items():
    path.write_text(text, encoding="utf-8")
    print(f"PASS: {path.name} updated")
