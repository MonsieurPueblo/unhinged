"""Kopiert unhinged.html nach docs/index.html und lädt die Website auf GitHub hoch.

python veroeffentlichen.py              veröffentlichen
python veroeffentlichen.py --nur-bauen  nur bauen, nichts hochladen
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def build():
    output = ROOT / "docs" / "index.html"
    output.parent.mkdir(exist_ok=True)
    shutil.copyfile(ROOT / "unhinged.html", output)


def git(*args):
    subprocess.run(["git", *args], cwd=ROOT, check=True)


def publish():
    git("add", "-A")
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode:
        git("commit", "-m", "Website aktualisieren", "-m", "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>")
    git("push", "-u", "origin", "main")


if __name__ == "__main__":
    build()
    if "--nur-bauen" not in sys.argv:
        publish()
    print("\nÖffentliche Website gebaut: https://monsieurpueblo.github.io/unhinged/")
