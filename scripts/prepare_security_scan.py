from pathlib import Path
import subprocess
import tempfile
import shutil

ROOT = Path(__file__).resolve().parent.parent

files = subprocess.check_output(
    [
        "git", "ls-files",
        "--cached", "--others",
        "--exclude-standard", "-z"
    ],
    cwd=ROOT
).decode("utf-8").split("\0")

output = Path(tempfile.mkdtemp(prefix="yjr-security-"))

count = 0

for name in sorted(set(files)):
    if not name:
        continue

    source = ROOT / name

    if source.is_symlink():
        raise RuntimeError(f"Unexpected symlink: {name}")

    if not source.is_file():
        continue

    target = output / name
    target.parent.mkdir(parents=True, exist_ok=True)

    shutil.copy2(source, target)
    count += 1

print(output.as_posix())
