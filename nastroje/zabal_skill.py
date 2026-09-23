#!/usr/bin/env python3
"""Zabalí skill zapisovateľa do dist/broers-zapisovatel.zip na nahratie do Claude appky.

Spustenie:  python nastroje/zabal_skill.py
Zip je deterministický (pevný čas, zoradené súbory), takže test vie overiť, že nie je zastaraný.
"""
import sys
import zipfile
from pathlib import Path

KOREN = Path(__file__).resolve().parents[1]
SKILL = KOREN / ".claude" / "skills" / "broers-zapisovatel"
CIEL = KOREN / "dist" / "broers-zapisovatel.zip"


def subory():
    for p in sorted(SKILL.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc":
            yield p


def obsah():
    """(cesta v zipe, bajty) pre každý súbor skillu."""
    return [(f"{SKILL.name}/{p.relative_to(SKILL).as_posix()}", p.read_bytes()) for p in subory()]


def zabal(ciel: Path = CIEL) -> Path:
    ciel.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ciel, "w", zipfile.ZIP_DEFLATED) as z:
        for meno, data in obsah():
            info = zipfile.ZipInfo(meno, date_time=(2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, data)
    return ciel


if __name__ == "__main__":
    print(zabal())
    sys.exit(0)
