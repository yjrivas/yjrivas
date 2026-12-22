from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
path = ROOT / "scripts" / "generate_banners.py"

source = path.read_text(encoding="utf-8")

duplicate = (
    '                href="data:image/png;base64,{logo_data}"\n'
)

if duplicate in source:
    source = source.replace(duplicate, "", 1)

    compile(source, str(path), "exec")
    path.write_text(source, encoding="utf-8")

    print("PASS: Duplicate embedded image removed")
else:
    print("SKIP: Duplicate attribute not found")
