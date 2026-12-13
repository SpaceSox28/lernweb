#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baut content/index.json aus allen Inhaltsdateien.

Laeuft lokal (serve.py) und in der GitHub-Action vor dem Deployment.
Aufruf: python3 tools/build_index.py
"""

import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
INDEX = CONTENT / "index.json"


def build_index(quiet=False):
    CONTENT.mkdir(parents=True, exist_ok=True)
    inhalte = []
    fehler = []

    for datei in sorted(CONTENT.glob("*.json")):
        if datei.name == "index.json":
            continue
        try:
            data = json.loads(datei.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError("Oberste Ebene muss ein JSON-Objekt sein")
            inhalte.append(
                {
                    "datei": datei.name,
                    "id": data.get("id") or datei.stem,
                    "titel": data.get("titel") or datei.stem,
                    "untertitel": data.get("untertitel", ""),
                    "fach": data.get("fach", ""),
                    "icon": data.get("icon", "\U0001F4D8"),
                    "farbe": data.get("farbe", "#2563eb"),
                }
            )
        except Exception as exc:  # noqa: BLE001
            fehler.append((datei.name, str(exc)))

    index = {
        "version": 1,
        "erzeugt": datetime.now().isoformat(timespec="seconds"),
        "inhalte": inhalte,
    }
    INDEX.write_text(
        json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    if not quiet:
        print("Gefundene Inhalte: %d" % len(inhalte))
        for eintrag in inhalte:
            print("  - %-30s %s" % (eintrag["datei"], eintrag["titel"]))
        for name, meldung in fehler:
            print("  ! %s: %s" % (name, meldung))
    return index


if __name__ == "__main__":
    build_index()
