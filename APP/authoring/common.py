# -*- coding: utf-8 -*-
"""Kleine Bauhelfer fuer die Inhaltsdateien (einmaliger Authoring-Schritt)."""


def t(s):
    return {"typ": "text", "inhalt": s}


def h(s):
    return {"typ": "ueberschrift", "text": s}


def li(*punkte, geordnet=False, titel=None):
    block = {"typ": "liste", "punkte": list(punkte)}
    if geordnet:
        block["geordnet"] = True
    if titel:
        block["titel"] = titel
    return block


def tab(kopf, zeilen, titel=None, mono=None):
    block = {"typ": "tabelle", "kopf": list(kopf), "zeilen": [list(z) for z in zeilen]}
    if titel:
        block["titel"] = titel
    if mono:
        block["mono"] = list(mono) if isinstance(mono, (list, tuple)) else [mono]
    return block


def code(s, ausgabe=None, titel=None):
    block = {"typ": "code", "code": s}
    if ausgabe is not None:
        block["ausgabe"] = ausgabe
    if titel:
        block["titel"] = titel
    return block


def _hinweis(art, inhalt=None, punkte=None, titel=None):
    block = {"typ": "hinweis", "art": art}
    if inhalt is not None:
        block["inhalt"] = inhalt
    if punkte is not None:
        block["punkte"] = list(punkte)
    if titel:
        block["titel"] = titel
    return block


def merke(inhalt=None, punkte=None, titel=None):
    return _hinweis("merke", inhalt, punkte, titel)


def achtung(inhalt=None, punkte=None, titel=None):
    return _hinweis("achtung", inhalt, punkte, titel)


def tipp(inhalt=None, punkte=None, titel=None):
    return _hinweis("tipp", inhalt, punkte, titel)


def info(inhalt=None, punkte=None, titel=None):
    return _hinweis("info", inhalt, punkte, titel)


def fehler(inhalt=None, punkte=None, titel=None):
    return _hinweis("fehler", inhalt, punkte, titel)


def steps(*schritte, titel=None):
    items = []
    for s in schritte:
        if isinstance(s, (tuple, list)):
            items.append({"t": s[0], "d": s[1] if len(s) > 1 else ""})
        else:
            items.append({"d": s})
    block = {"typ": "schritte", "schritte": items}
    if titel:
        block["titel"] = titel
    return block


def formel(f, hinweis=None):
    block = {"typ": "formel", "formel": f}
    if hinweis:
        block["hinweis"] = hinweis
    return block


def check(*punkte, titel=None):
    block = {"typ": "checkliste", "punkte": list(punkte)}
    if titel:
        block["titel"] = titel
    return block


def svg_block(svg, titel=None, text=None):
    block = {"typ": "svg", "svg": svg}
    if titel:
        block["titel"] = titel
    if text:
        block["text"] = text
    return block


def _basis(frage, typ, thema, abschnitt, schwierigkeit, tipp, weg, erklaerung, code_text, code_titel, code_ausgabe):
    block = {
        "typ": typ,
        "frage": frage,
        "thema": thema,
        "abschnitt": abschnitt,
        "schwierigkeit": schwierigkeit,
        "tipp": tipp,
        "weg": weg,
        "erklaerung": erklaerung,
    }
    if code_text:
        block["code"] = code_text
    if code_titel:
        block["codeTitel"] = code_titel
    if code_ausgabe:
        block["codeAusgabe"] = code_ausgabe
    return block


def q(frage, optionen, richtig, thema, abschnitt, schwierigkeit=1, tipp="", weg="", erklaerung="", **kw):
    block = _basis(frage, kw.pop("typ", "single"), thema, abschnitt, schwierigkeit, tipp, weg, erklaerung, None, None, None)
    block["optionen"] = list(optionen)
    block["richtig"] = list(richtig) if isinstance(richtig, (list, tuple)) else [richtig]
    block.update(kw)
    return block


def qk(frage, loesungen, thema, abschnitt, schwierigkeit=1, tipp="", weg="", erklaerung="", **kw):
    block = _basis(frage, "kurz", thema, abschnitt, schwierigkeit, tipp, weg, erklaerung, None, None, None)
    block["loesungen"] = list(loesungen)
    block.update(kw)
    return block


def ql(text, luecken, thema, abschnitt, schwierigkeit=1, tipp="", weg="", erklaerung="", **kw):
    frage = kw.pop("frage", "Ergänze die Lücken.")
    block = _basis(frage, "luecke", thema, abschnitt, schwierigkeit, tipp, weg, erklaerung, None, None, None)
    block["text"] = text
    block["luecken"] = [list(x) if isinstance(x, (list, tuple)) else [x] for x in luecken]
    block.update(kw)
    return block


def qr(frage, schritte, thema, abschnitt, schwierigkeit=1, tipp="", weg="", erklaerung="", **kw):
    block = _basis(frage, "reihenfolge", thema, abschnitt, schwierigkeit, tipp, weg, erklaerung, None, None, None)
    block["schritte"] = list(schritte)
    block.update(kw)
    return block


def karte(vorne, hinten, beispiel="", hinweis=""):
    return {"vorne": vorne, "hinten": hinten, "beispiel": beispiel, "hinweis": hinweis}


def kapitel(kid, name, beschreibung, *karten):
    return {"id": kid, "kapitel": name, "beschreibung": beschreibung, "karten": list(karten)}
