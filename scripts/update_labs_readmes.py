from pathlib import Path
from html import escape
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets" / "projects" / "labs"

LABS = [
    ("computer-science",
     "Computer Science",
     "Ciencias de la Computación"),

    ("software-engineering",
     "Software Engineering",
     "Ingeniería de Software"),

    ("quality-engineering",
     "Quality Engineering",
     "Ingeniería de Calidad"),

    ("devsecops",
     "DevSecOps",
     "DevSecOps"),

    ("education",
     "Education & Knowledge",
     "Educación y Conocimiento"),

    ("ai-innovation",
     "AI & Innovation",
     "IA e Innovación"),
]

FILES = {
    "README.md": (
        "en",
        "## Portfolio & Open Source",
        "Turning knowledge into practical solutions.",
        "Explore my public repositories",
    ),
    "README.es.md": (
        "es",
        "## Portafolio y código abierto",
        "Transformando el conocimiento en soluciones prácticas.",
        "Explorar mis repositorios públicos",
    ),
}

START = "<!-- yjr-labs:start -->"
END = "<!-- yjr-labs:end -->"

for lab_id, _, _ in LABS:
    for lang in ("en", "es"):
        for theme in ("dark", "light"):
            path = ASSETS / f"{lab_id}-{lang}-{theme}.svg"

            if not path.is_file():
                raise SystemExit(f"ERROR: Missing {path.name}")

            ET.parse(path)

print("PASS: All 24 SVG resources validated.")


def picture(lab, lang):
    lab_id, en, es = lab
    title = escape(en if lang == "en" else es)
    base = f"./assets/projects/labs/{lab_id}-{lang}"

    return (
        "<picture>"
        f'<source media="(prefers-color-scheme: dark)" '
        f'srcset="{base}-dark.svg">'
        f'<source media="(prefers-color-scheme: light)" '
        f'srcset="{base}-light.svg">'
        f'<img src="{base}-light.svg" '
        f'alt="{title}" width="400">'
        "</picture>"
    )


def build_section(lang, subtitle, link_text):
    lines = [
        START,
        "",
        "### YJR Labs",
        "",
        f"*{subtitle}*",
        "",
        '<div align="center">',
        "<table>",
    ]

    for index in range(0, len(LABS), 2):
        lines.append("<tr>")

        for lab in LABS[index:index + 2]:
            lines.extend([
                '<td width="50%" valign="top">',
                picture(lab, lang),
                "</td>",
            ])

        lines.append("</tr>")

    lines.extend([
        "</table>",
        "</div>",
        "",
        f"[{link_text}]"
        "(https://github.com/yjrivas?tab=repositories)",
        "",
        END,
    ])

    return "\n".join(lines)


updates = {}

for filename, config in FILES.items():
    lang, heading, subtitle, link_text = config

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

    matches = list(re.finditer(
        r"^" + re.escape(heading) + r"[ \t]*$",
        content,
        re.MULTILINE,
    ))

    if len(matches) != 1:
        raise SystemExit(f"ERROR: Heading not found in {filename}")

    position = matches[0].end()

    block = build_section(lang, subtitle, link_text)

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

print("SUCCESS: YJR Labs integrated into both README files.")
