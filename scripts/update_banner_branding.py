from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
path = ROOT / "scripts" / "generate_banners.py"

source = path.read_text(encoding="utf-8")

if "import base64" not in source:
    source = source.replace(
        "from pathlib import Path",
        "from pathlib import Path\nimport base64",
        1
    )

old = '    t = LANGUAGES[lang]'

new = '''    t = LANGUAGES[lang]

    logo_color = "white" if theme == "dark" else "black"

    logo_path = (
        ROOT / "assets" / "branding" / "production"
        / f"monogram-{logo_color}.png"
    )

    logo_data = base64.b64encode(
        logo_path.read_bytes()
    ).decode("ascii")'''

if "logo_data = base64" not in source:
    if old not in source:
        raise RuntimeError("Language configuration not found")

    source = source.replace(old, new, 1)

pattern = (
    r'<circle cx="1000" cy="160" r="100".*?'
    r'<circle cx="1000" cy="260" r="4"\s*'
    r'fill="\{c\[\'accent\'\]\}"/>'
)

replacement = '''<image
                x="880" y="40"
                width="240" height="240"
                preserveAspectRatio="xMidYMid meet"
                href="data:image/png;base64,{logo_data}"
                xmlns:xlink="http://www.w3.org/1999/xlink"
                xlink:href="data:image/png;base64,{logo_data}"
            />'''

if 'href="data:image/png;base64,{logo_data}"' not in source:
    source, count = re.subn(
        pattern,
        replacement,
        source,
        flags=re.DOTALL
    )

    if count != 1:
        raise RuntimeError(
            f"Expected one provisional logo, found {count}"
        )

compile(source, str(path), "exec")

path.write_text(source, encoding="utf-8")

print("PASS: Original branding integrated")
print("PASS: Generator syntax validated")
