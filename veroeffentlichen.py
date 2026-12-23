"""Verschlüsselt unhinged.html nach docs/index.html und lädt die Website auf GitHub hoch.

python veroeffentlichen.py              veröffentlichen
python veroeffentlichen.py --neu        neuer Zugangslink, der alte wird ungültig
python veroeffentlichen.py --nur-bauen  nur verschlüsseln, nichts hochladen
"""
import base64
import os
import secrets
import subprocess
import sys
from pathlib import Path

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = Path(__file__).resolve().parent
LINK_FILE = ROOT / "zugangslink.txt"
SITE_URL = "https://monsieurpueblo.github.io/unhinged/"
FILES = [".gitignore", "README.md", "unhinged.html", "sperrseite.html", "veroeffentlichen.py", "docs/index.html"]


def load_link(renew):
    if renew or not LINK_FILE.exists():
        key = base64.urlsafe_b64encode(secrets.token_bytes(32)).decode().rstrip("=")
        LINK_FILE.write_text(f"{SITE_URL}#k={key}\n", encoding="ascii")
    return LINK_FILE.read_text(encoding="ascii").strip()


def build(link):
    key = link.split("#k=")[1]
    key = base64.urlsafe_b64decode(key + "=" * (-len(key) % 4))
    nonce = os.urandom(12)
    data = nonce + AESGCM(key).encrypt(nonce, (ROOT / "unhinged.html").read_bytes(), None)
    template = (ROOT / "sperrseite.html").read_text(encoding="utf-8")
    output = ROOT / "docs" / "index.html"
    output.parent.mkdir(exist_ok=True)
    output.write_text(template.replace("__DATA__", base64.b64encode(data).decode()), encoding="utf-8")


def git(*args):
    subprocess.run(["git", *args], cwd=ROOT, check=True)


def publish():
    git("add", *FILES)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT).returncode:
        git("commit", "-m", "Website aktualisieren")
    git("push", "-u", "origin", "main")


if __name__ == "__main__":
    link = load_link("--neu" in sys.argv)
    build(link)
    if "--nur-bauen" not in sys.argv:
        publish()
    print(f"\nZugangslink (auch in {LINK_FILE.name}):\n{link}")
