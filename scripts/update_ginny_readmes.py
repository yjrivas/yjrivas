from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets" / "projects" / "ginny"

START = "<!-- yjr-ginny:start -->"
END = "<!-- yjr-ginny:end -->"
LABS_END = "<!-- yjr-labs:end -->"

FILES = {
    "README.md": {
        "lang": "en",
        "heading": "Featured research initiative",
        "description": (
            "**Ginny** is a personal research and creative "
            "initiative exploring local artificial intelligence, "
            "language models, intelligent agents, and "
            "privacy-conscious AI applications."
        ),
        "status": (
            "*Currently in the conceptual and "
            "experimental stage.*"
        ),
        "alt": "Ginny - Research, AI and Innovation",
    },
    "README.es.md": {
        "lang": "es",
        "heading": "Iniciativa de investigacion destacada",
        "description": (
            "**Ginny** es una iniciativa personal de "
            "investigacion y creatividad orientada a explorar "
            "la inteligencia artificial local, los modelos "
            "de lenguaje, los agentes inteligentes y las "
            "aplicaciones de IA centradas en la privacidad."
        ),
        "status": (
            "*Actualmente en fase conceptual "
            "y experimental.*"
        ),
        "alt": "Ginny - Investigacion, IA e Innovacion",
    },
}

# Restore Spanish accents using Unicode escapes.
es = FILES["README.es.md"]

for key in ("heading", "description", "alt"):
    es[key] = es[key].replace(
        "investigacion", "investigaci\u00f3n"
    ).replace(
        "Investigacion", "Investigaci\u00f3n"
    ).replace(
        "Innovacion", "Innovaci\u00f3n"
    )

for lang in ("en", "es"):
    for theme in ("dark", "light"):
        path = ASSETS / f"ginny-{lang}-{theme}.svg"

        if not path.is_file():
            raise SystemExit(f"ERROR: Missing {path.name}")

        ET.parse(path)

        print(f"PASS: {path.name}")

updates = {}

for filename, config in FILES.items():
    path = ROOT / filename
    content = path.read_text(encoding="utf-8")

    if content.count(START) != content.count(END):
        raise SystemExit(f"ERROR: Unbalanced markers in {filename}")

    content = re.sub(
        re.escape(START) + r".*?" + re.escape(END),
        "",
        content,
        flags=re.DOTALL,
    )

    if content.count(LABS_END) != 1:
        raise SystemExit(f"ERROR: YJR Labs marker in {filename}")

    lang = config["lang"]
    base = f"./assets/projects/ginny/ginny-{lang}"

    block = "\n".join([
        START,
        "",
        f'### {config["heading"]}',
        "",
        config["description"],
        "",
        '<div align="center">',
        "<picture>",
        '  <source media="(prefers-color-scheme: dark)" '
        f'srcset="{base}-dark.svg">',
        '  <source media="(prefers-color-scheme: light)" '
        f'srcset="{base}-light.svg">',
        f'  <img src="{base}-light.svg" '
        f'alt="{config["alt"]}" width="800">',
        "</picture>",
        "</div>",
        "",
        config["status"],
        "",
        END,
    ])

    before, after = content.split(LABS_END, 1)

    updates[path] = (
        before
        + LABS_END
        + "\n\n"
        + block
        + "\n\n"
        + after.lstrip("\n")
    )

for path, content in updates.items():
    path.write_text(content, encoding="utf-8")
    print(f"PASS: {path.name} updated")

print("SUCCESS: Ginny integrated into both README files.")
