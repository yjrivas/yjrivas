from pathlib import Path
import ast

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "update_technology_readmes.py"

source = SCRIPT.read_text(encoding="utf-8")
tree = ast.parse(source)

replacement = '''def build_section(lang):
    en = lang == "en"

    heading = (
        "## Technology ecosystem"
        if en else
        "## Ecosistema tecnológico"
    )

    lines = [
        heading,
        "",
        (
            "| Domain | Icons | Technologies |"
            if en else
            "| Área | Iconos | Tecnologías |"
        ),
        "| :--- | :--- | :--- |",
    ]

    for group in GROUPS:
        icons = icon_row(group["icons"])

        icons = icons.replace(
            'width="38" height="38"',
            'width="46" height="46"'
        )

        lines.append(
            f'| **{group[lang]}** | {icons} | {group["text"]} |'
        )

    security = (
        "Security & DevSecOps"
        if en else
        "Seguridad y DevSecOps"
    )

    lines.append(
        f"| **{security}** | — | Gitleaks · Zizmor |"
    )

    exploring_icons = icon_row(EXPLORING).replace(
        'width="38" height="38"',
        'width="46" height="46"'
    )

    lines.extend([
        "",
        "### Currently exploring" if en
        else "### Actualmente explorando",
        "",
        exploring_icons,
        "",
        "**Kubernetes · Terraform · Wagtail · Ollama**",
        "",
        (
            "Currently exploring local AI through Ollama, "
            "with an interest in large language models, "
            "privacy-conscious AI applications, "
            "and intelligent agents."
        ) if en else (
            "Actualmente exploro la inteligencia artificial "
            "local mediante Ollama, con interés en los modelos "
            "de lenguaje, las aplicaciones de IA orientadas "
            "a la privacidad y los agentes inteligentes."
        ),
        "",
        "",
    ])

    return "\\\\n".join(lines)
'''

matches = [
    node for node in tree.body
    if isinstance(node, ast.FunctionDef)
    and node.name == "build_section"
]

if len(matches) != 1:
    raise SystemExit("ERROR: build_section not uniquely found")

node = matches[0]
lines = source.splitlines(keepends=True)

updated = (
    "".join(lines[:node.lineno - 1])
    + replacement
    + "\n"
    + "".join(lines[node.end_lineno:])
)

ast.parse(updated)

SCRIPT.write_text(updated, encoding="utf-8")

print("PASS: Technology layout updated.")
print("PASS: Python syntax validated.")
