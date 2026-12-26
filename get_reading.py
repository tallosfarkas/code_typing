"""Download the source of the projects used in the Read steps into reading/.

The files are only for reading: nothing is installed and none of it is run.
"""

import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    target = ROOT / "reading"
    with tempfile.TemporaryDirectory() as tmp:
        # One fixed platform, so everybody gets the same files on any computer.
        subprocess.run([
            sys.executable, "-m", "pip", "download", "--quiet", "--no-deps",
            "--only-binary=:all:", "--python-version", "313",
            "--platform", "manylinux2014_x86_64", "--platform", "any",
            "-d", tmp, "-r", str(ROOT / "reading.txt"),
        ], check=True)
        for wheel in sorted(Path(tmp).glob("*.whl")):
            with zipfile.ZipFile(wheel) as z:
                z.extractall(target, [n for n in z.namelist() if n.endswith(".py") or "/licenses/" in n.lower()])
            print("ready:", wheel.name.split("-")[0])
    print(f"Open {target} in your editor.")


if __name__ == "__main__":
    main()
