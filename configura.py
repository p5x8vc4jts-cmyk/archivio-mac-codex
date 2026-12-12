"""Private local storage for the dashboard and optional chat bridge."""
import os
import secrets
from pathlib import Path

os.umask(0o077)
DATA = Path.home() / "Library" / "Application Support" / "ArchivioMacCodex"
DATA.mkdir(mode=0o700, parents=True, exist_ok=True)
if DATA.is_symlink() or DATA.stat().st_uid != os.getuid():
    raise SystemExit("Cartella dati non sicura")
DATA.chmod(0o700)
SECRET = DATA / "chiave"
if not SECRET.exists():
    with SECRET.open("x") as stream:
        stream.write(secrets.token_hex(32))
KEY = SECRET.read_text().strip()
if len(KEY) != 64 or not all(c in "0123456789abcdef" for c in KEY):
    raise SystemExit("Chiave locale non valida")
PORT = 48938
