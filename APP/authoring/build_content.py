#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Schreibt die beiden Inhaltsdateien und prüft sie auf offensichtliche Fehler."""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import python_content  # noqa: E402
import rsa_content  # noqa: E402
import wege  # noqa: E402

CONTENT = ROOT / "content"
TYPEN = {"single", "multi", "kurz", "luecke", "reihenfolge"}
BLOECKE = {"text", "liste", "tabelle", "code", "hinweis", "schritte", "formel", "ueberschrift", "svg", "checkliste", "bild"}


def validate(data):
    fehler = []
    section_ids = set()
    for section in data["abschnitte"]:
        if section["id"] in section_ids:
            fehler.append(f"doppelte Abschnitts-ID: {section['id']}")
        section_ids.add(section["id"])
        if not section.get("titel"):
            fehler.append(f"Abschnitt {section['id']} ohne Titel")
        for block in section.get("bloecke", []):
            if block.get("typ") not in BLOECKE:
                fehler.append(f"{section['id']}: unbekannter Blocktyp {block.get('typ')}")

    qids = set()
    for i, frage in enumerate(data["fragen"], 1):
        qid = frage.get("id", f"q{i}")
        if qid in qids:
            fehler.append(f"doppelte Fragen-ID: {qid}")
        qids.add(qid)
        if frage.get("typ") not in TYPEN:
            fehler.append(f"{qid}: unbekannter Typ {frage.get('typ')}")
        if not frage.get("frage"):
            fehler.append(f"{qid}: keine Frage")
        if frage.get("abschnitt") and frage["abschnitt"] not in section_ids:
            fehler.append(f"{qid}: unbekannter Abschnitt {frage['abschnitt']}")
        if frage.get("typ") in ("single", "multi"):
            if not frage.get("optionen") or not frage.get("richtig"):
                fehler.append(f"{qid}: Optionen oder richtig fehlen")
            elif any(not (0 <= r < len(frage["optionen"])) for r in frage["richtig"]):
                fehler.append(f"{qid}: richtig-Index außerhalb der Optionen")
        if frage.get("typ") == "kurz" and not frage.get("loesungen"):
            fehler.append(f"{qid}: keine Lösungen")
        if frage.get("typ") == "luecke":
            if not frage.get("text") or not frage.get("luecken"):
                fehler.append(f"{qid}: Lückentext unvollständig")
            else:
                import re
                nummern = {int(n) for n in re.findall(r"\{\{(\d+)\}\}", frage["text"])}
                if nummern != set(range(1, len(frage["luecken"]) + 1)):
                    fehler.append(f"{qid}: Lückennummern passen nicht")
        if frage.get("typ") == "reihenfolge" and len(frage.get("schritte", [])) < 2:
            fehler.append(f"{qid}: zu wenige Schritte")
        for feld in ("tipp", "weg", "erklaerung"):
            if not frage.get(feld):
                fehler.append(f"{qid}: {feld} fehlt")

    karten_keys = set()
    for chapter in data["vokabeln"]:
        if not chapter.get("karten"):
            fehler.append(f"Vokabelkapitel {chapter.get('id')} ist leer")
        for card in chapter["karten"]:
            key = (chapter["id"], card["vorne"])
            if key in karten_keys:
                fehler.append(f"doppelte Karte: {key}")
            karten_keys.add(key)
            if not card.get("vorne") or not card.get("hinten"):
                fehler.append(f"Karte ohne Vorder-/Rückseite: {key}")

    return fehler


def main():
    CONTENT.mkdir(parents=True, exist_ok=True)
    for datei, data, ergaenzungen in (
        ("python.json", python_content.CONTENT, wege.PYTHON),
        ("rsa.json", rsa_content.CONTENT, wege.RSA),
    ):
        for i, frage in enumerate(data["fragen"], 1):
            if not frage.get("weg"):
                frage["weg"] = ergaenzungen.get(i, frage.get("erklaerung", ""))
    alles_ok = True
    for datei, data in (("python.json", python_content.CONTENT), ("rsa.json", rsa_content.CONTENT)):
        fehler = validate(data)
        if fehler:
            alles_ok = False
            print(f"{datei}: {len(fehler)} Fehler")
            for f in fehler:
                print("  -", f)
        else:
            print(f"{datei}: ok ({len(data['abschnitte'])} Abschnitte, {len(data['fragen'])} Fragen, "
                  f"{sum(len(k['karten']) for k in data['vokabeln'])} Karten)")
        (CONTENT / datei).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if not alles_ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
