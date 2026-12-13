# -*- coding: utf-8 -*-
"""Inhalt RSA & Zahlentheorie – Abschnitte, Aufgaben, Vokabeln und Formeln."""

from common import (
    t, h, li, tab, code, merke, achtung, tipp, info, fehler, steps, formel,
    check, svg_block, q, qk, ql, qr, karte, kapitel,
)

ABSCHNITTE = []

# ---------------------------------------------------------------- B1
ABSCHNITTE.append({
    "id": "teiler",
    "nr": "B1",
    "titel": "Teiler und Teilermengen",
    "bloecke": [
        t("Ein **Teiler** einer Zahl ist eine Zahl, durch die man ohne Rest teilen kann. "
          "Eine Zahl `a` ist durch `b` teilbar, wenn bei `a : b` kein Rest bleibt."),
        t("Die Teiler von 12 sind **1, 2, 3, 4, 6 und 12**. Denn:"),
        tab(["Rechnung", "Ergebnis"],
            [["12 : 1", "12"], ["12 : 2", "6"], ["12 : 3", "4"],
             ["12 : 4", "3"], ["12 : 6", "2"], ["12 : 12", "1"]],
            mono=0),
        t("Die **Teilermenge** `T(n)` enthält alle positiven Teiler einer Zahl `n`:"),
        formel("T(12) = {1, 2, 3, 4, 6, 12}"),
        steps(
            "Prüfe, durch welche natürlichen Zahlen sich n ohne Rest teilen lässt.",
            "Schreibe alle passenden Teiler auf.",
            "Achte darauf, keinen Teiler zu vergessen.",
            "Kontrolliere, dass 1 und die Zahl selbst enthalten sind.",
            titel="So bestimmst du eine Teilermenge",
        ),
        tipp("Teiler treten häufig paarweise auf: Bei 12 sind 1 und 12 ein Paar, 2 und 6 sowie 3 und 4. "
             "Wenn du ein Paar gefunden hast, kannst du beide notieren."),
        merke("Jede Zahl ist durch 1 und durch sich selbst teilbar. Deshalb sind 1 und n immer in T(n) enthalten."),
    ],
})

# ---------------------------------------------------------------- B2
ABSCHNITTE.append({
    "id": "primzahlen",
    "nr": "B2",
    "titel": "Primzahlen und Primfaktorzerlegung",
    "bloecke": [
        t("Eine **Primzahl** ist eine natürliche Zahl größer als 1, die genau zwei positive Teiler besitzt: "
          "1 und sich selbst."),
        tab(["Zahl", "Primzahl?", "Begründung"],
            [["2", "Ja", "Teiler: 1 und 2"],
             ["3", "Ja", "Teiler: 1 und 3"],
             ["4", "Nein", "Teiler: 1, 2 und 4"],
             ["5", "Ja", "Teiler: 1 und 5"],
             ["9", "Nein", "Teiler: 1, 3 und 9"],
             ["11", "Ja", "Teiler: 1 und 11"]],
            mono=0, titel="Primzahlen erkennen"),
        achtung("Die Zahl **1 ist keine Primzahl**, denn sie hat nur einen positiven Teiler. "
                "Auch 0 ist keine Primzahl."),
        h("Primfaktorzerlegung"),
        t("Bei der **Primfaktorzerlegung** wird eine Zahl als Produkt von Primzahlen geschrieben. "
          "Beispiel 264:"),
        steps(
            ("264 = 2 · 132", "Die 2 ist prim und bleibt stehen."),
            ("132 = 2 · 66", "Auch die nächste 2 ist prim."),
            ("66 = 2 · 33", "Wieder eine 2."),
            ("33 = 3 · 11", "3 und 11 sind prim."),
            ("Ergebnis", "264 = 2 · 2 · 2 · 3 · 11 = 2³ · 3 · 11."),
            titel="Schritt für Schritt",
        ),
        t("Die Zerlegung ist vollständig, wenn nur noch Primzahlen als Faktoren vorkommen. "
          "Die Hochzahl 3 in `2³` bedeutet, dass die 2 drei Mal als Faktor vorkommt."),
        tipp("Beginne mit der kleinsten Primzahl, die passt. Prüfe dann jeden Faktor: Ist er prim, bleibt er stehen; "
             "ist er keine Primzahl, zerlegst du ihn weiter."),
        fehler("`264 = 2 · 132` ist noch keine vollständige Primfaktorzerlegung, weil 132 keine Primzahl ist."),
    ],
})

# ---------------------------------------------------------------- B3
ABSCHNITTE.append({
    "id": "ggt",
    "nr": "B3",
    "titel": "ggT und euklidischer Algorithmus",
    "bloecke": [
        t("Der **größte gemeinsame Teiler** (ggT) zweier Zahlen ist die größte Zahl, die beide Zahlen ohne Rest teilt."),
        tab(["Zahl", "Teiler"],
            [["12", "1, 2, 3, 4, 6, 12"],
             ["18", "1, 2, 3, 6, 9, 18"]],
            mono=0, titel="Teiler vergleichen"),
        t("Gemeinsame Teiler sind 1, 2, 3 und 6. Also gilt: **ggT(12, 18) = 6**."),
        h("Euklidischer Algorithmus"),
        t("Der euklidische Algorithmus berechnet den ggT durch wiederholte Division mit Rest. Beispiel ggT(32, 9):"),
        steps(
            ("32 = 3 · 9 + 5", "32 durch 9 teilen: Ergebnis 3, Rest 5."),
            ("9 = 1 · 5 + 4", "Jetzt den vorherigen Divisor 9 durch den Rest 5 teilen."),
            ("5 = 1 · 4 + 1", "Weiter mit 5 durch 4."),
            ("4 = 4 · 1 + 0", "Der Rest ist 0 – hier endet das Verfahren."),
            ("Ergebnis", "Der letzte von 0 verschiedene Rest ist 1. Also ggT(32, 9) = 1."),
            titel="Division mit Rest",
        ),
        merke("Immer die größere Zahl durch die kleinere teilen. Danach mit dem vorherigen Divisor und dem neuen Rest "
              "weitermachen. Sobald der Rest 0 ist, ist der vorherige Rest der ggT."),
        tipp("Schreibe die Divisionen untereinander. Der Rest der aktuellen Zeile wird in der nächsten Zeile zum Divisor."),
    ],
})

# ---------------------------------------------------------------- B4
ABSCHNITTE.append({
    "id": "teilerfremd",
    "nr": "B4",
    "titel": "Teilerfremdheit",
    "bloecke": [
        t("Zwei Zahlen heißen **teilerfremd**, wenn ihr größter gemeinsamer Teiler 1 ist."),
        tab(["Rechnung", "ggT", "Teilerfremd?"],
            [["ggT(8, 15)", "1", "Ja"],
             ["ggT(8, 12)", "4", "Nein"],
             ["ggT(32, 9)", "1", "Ja"],
             ["ggT(12, 18)", "6", "Nein"]],
            mono=0),
        t("Teilerfremd bedeutet **nicht**, dass die Zahlen selbst Primzahlen sein müssen. "
          "8 und 15 sind zum Beispiel beide keine Primzahlen, aber sie haben keinen gemeinsamen Teiler außer 1."),
        t("Für RSA muss der öffentliche Exponent `e` teilerfremd zu `φ(n)` sein:"),
        formel("ggT(e, φ(n)) = 1", "Nur dann existiert ein modulares Inverses d."),
        merke("Teilerfremd heißt: Der ggT ist 1. Die Zahlen dürfen trotzdem zusammengesetzt sein."),
        tipp("Berechne zuerst den ggT mit dem euklidischen Algorithmus. Ist er 1, sind die Zahlen teilerfremd."),
    ],
})

# ---------------------------------------------------------------- B5
ABSCHNITTE.append({
    "id": "bezout",
    "nr": "B5",
    "titel": "Erweiterter Euklid und Bézout",
    "bloecke": [
        t("Der **erweiterte euklidische Algorithmus** berechnet nicht nur den ggT, sondern stellt ihn als "
          "Linearkombination der beiden Ausgangszahlen dar."),
        formel("ggT(a, b) = x · a + y · b", "Die Zahlen x und y heißen Bézout-Koeffizienten."),
        t("Beispiel mit 32 und 9. Zuerst der normale Euklid:"),
        code("32 = 3 · 9 + 5\n9 = 1 · 5 + 4\n5 = 1 · 4 + 1\n4 = 4 · 1 + 0", titel="Vorwärts rechnen"),
        t("Jetzt rückwärts einsetzen. Aus `5 = 1 · 4 + 1` folgt `1 = 5 - 1 · 4`. "
          "Aus `9 = 1 · 5 + 4` folgt `4 = 9 - 1 · 5`."),
        steps(
            ("1 = 5 - 1 · 4", "Die letzte Gleichung mit Rest 1 nach 1 umstellen."),
            ("1 = 5 - (9 - 5)", "Für 4 den Ausdruck aus der vorherigen Gleichung einsetzen."),
            ("1 = 2 · 5 - 9", "Zusammenfassen: 5 - 9 + 5 = 2 · 5 - 9."),
            ("5 = 32 - 3 · 9", "Die erste Gleichung nach 5 umstellen."),
            ("1 = 2 · (32 - 3 · 9) - 9", "Für 5 einsetzen."),
            ("1 = 2 · 32 - 7 · 9", "Ausrechnen und zusammenfassen."),
            titel="Rückwärts einsetzen",
        ),
        t("Damit gilt `1 = 2 · 32 + (-7) · 9`. Die Bézout-Koeffizienten sind **x = 2** und **y = -7**."),
        t("**Kontrolle:** 2 · 32 - 7 · 9 = 64 - 63 = 1."),
        merke("Der erweiterte Euklid ist wichtig, weil man mit ihm das modulare Inverse bestimmen kann – "
              "genau das braucht man bei der RSA-Schlüsselberechnung."),
        tipp("Arbeite von der letzten Division mit Rest 1 rückwärts. Ersetze jeden Rest durch die passende "
             "Differenz der vorherigen Zeile."),
    ],
})

# ---------------------------------------------------------------- B6
ABSCHNITTE.append({
    "id": "modulo",
    "nr": "B6",
    "titel": "Modulo – Rechnen mit Resten",
    "bloecke": [
        t("**Modulo** bedeutet: Man betrachtet den Rest einer Division."),
        tab(["Rechnung", "Bedeutung"],
            [["17 mod 5 = 2", "17 = 3 · 5 + 2"],
             ["20 mod 6 = 2", "20 = 3 · 6 + 2"],
             ["24 mod 8 = 0", "24 = 3 · 8 + 0"],
             ["81 mod 5 = 1", "81 = 16 · 5 + 1"]],
            mono=0),
        t("Bei einer Modulo-Rechnung ist nicht das Ergebnis der normalen Division wichtig, sondern der **Rest**."),
        formel("a mod m = r", "Wenn a durch m geteilt wird, bleibt der Rest r."),
        h("Modulo mit Potenz"),
        steps(
            ("Potenz berechnen", "3⁴ = 81."),
            ("Durch m teilen", "81 = 16 · 5 + 1."),
            ("Rest ablesen", "Der Rest ist 1. Also 3⁴ mod 5 = 1."),
            titel="Beispiel 3⁴ mod 5",
        ),
        merke("Modulo liefert den Rest, nicht den Quotienten. `17 mod 5 = 2`, weil 17 = 3 · 5 + 2."),
        tipp("Schreibe die Zahl als Vielfaches des Moduls plus Rest. Der Rest ist das Ergebnis."),
        achtung("Verwechsle `mod` nicht mit der normalen Division. Bei `17 : 5` ist das Ergebnis 3,4 – "
                "bei `17 mod 5` ist es 2."),
    ],
})

# ---------------------------------------------------------------- B7
ABSCHNITTE.append({
    "id": "phi",
    "nr": "B7",
    "titel": "Die Eulersche Phi-Funktion",
    "bloecke": [
        t("Die **Eulersche Phi-Funktion** `φ(n)` gibt an, wie viele positive ganze Zahlen kleiner oder gleich `n` "
          "zu `n` teilerfremd sind."),
        t("Beispiel n = 8. Die positiven Zahlen bis 8 sind 1, 2, 3, 4, 5, 6, 7, 8. "
          "Zu 8 teilerfremd sind 1, 3, 5 und 7. Also **φ(8) = 4**."),
        h("Formel für zwei verschiedene Primzahlen"),
        t("Sind `p` und `q` zwei unterschiedliche Primzahlen und ist `n = p · q`, dann gilt:"),
        formel("φ(n) = (p - 1) · (q - 1)"),
        steps(
            ("n berechnen", "n = 5 · 11 = 55."),
            ("Phi einsetzen", "φ(55) = (5 - 1) · (11 - 1)."),
            ("Ausrechnen", "φ(55) = 4 · 10 = 40."),
            titel="Beispiel p = 5, q = 11",
        ),
        achtung("`n` und `φ(n)` sind zwei verschiedene Werte. Für p = 5 und q = 11 ist n = 55, aber φ(n) = 40."),
        t("Für die RSA-Schlüsselberechnung mit zwei verschiedenen Primzahlen reicht normalerweise "
          "`φ(n) = (p - 1) · (q - 1)`."),
        merke("φ(n) zählt die zu n teilerfremden Zahlen bis n. Bei zwei verschiedenen Primzahlen gilt "
              "φ(n) = (p - 1)(q - 1)."),
        tipp("Ziehe zuerst von beiden Primzahlen 1 ab und multipliziere dann. Nicht p · q rechnen – das ist n."),
    ],
})

# ---------------------------------------------------------------- B8
ABSCHNITTE.append({
    "id": "inverses",
    "nr": "B8",
    "titel": "Das modulare Inverse",
    "bloecke": [
        t("Das **modulare Inverse** von `a` modulo `m` ist eine Zahl `x`, für die gilt:"),
        formel("a · x mod m = 1", "Andere Schreibweise: a · x ≡ 1 (mod m)."),
        t("Das bedeutet: Multipliziert man `a` und `x` und betrachtet den Rest bei Division durch `m`, "
          "muss 1 herauskommen."),
        t("Ein modulares Inverses existiert **genau dann**, wenn `a` und `m` teilerfremd sind:"),
        formel("ggT(a, m) = 1", "Ist der ggT nicht 1, gibt es kein modulares Inverses."),
        h("Beispiel: Inverses von 3 modulo 40"),
        t("Gesucht ist `x` mit `3 · x mod 40 = 1`. Eine passende Zahl ist 27, denn 3 · 27 = 81 und 81 mod 40 = 1."),
        steps(
            ("Euklid rechnen", "40 = 13 · 3 + 1, danach 3 = 3 · 1 + 0."),
            ("ggT prüfen", "Der letzte Rest ungleich 0 ist 1. Also existiert ein Inverses."),
            ("Nach 1 umstellen", "1 = 40 - 13 · 3."),
            ("Koeffizient vor 3 ablesen", "Der Koeffizient ist -13."),
            ("Modulo umrechnen", "-13 mod 40 = 27."),
            ("Kontrolle", "3 · 27 mod 40 = 81 mod 40 = 1."),
            titel="Mit dem erweiterten Euklid",
        ),
        merke("Das Inverse von a modulo m erfüllt a · x mod m = 1. Ein negatives Ergebnis wird durch Addition "
              "von m in den Bereich 0 bis m - 1 gebracht."),
        tipp("Kontrolliere am Ende immer mit `a · x mod m`. Nur wenn 1 herauskommt, ist x richtig."),
        fehler("Ein negatives Inverses wie -13 einfach stehen zu lassen ist unpraktisch. Gefragt ist meist die "
               "nichtnegative Zahl zwischen 0 und m - 1, hier 27."),
    ],
})

# ---------------------------------------------------------------- B9
ABSCHNITTE.append({
    "id": "rsa-idee",
    "nr": "B9",
    "titel": "RSA – die Grundidee",
    "bloecke": [
        t("**RSA** ist ein asymmetrisches Verschlüsselungsverfahren. Asymmetrisch bedeutet: Es gibt zwei "
          "unterschiedliche Schlüssel."),
        tab(["Schlüssel", "Eigenschaft", "Verwendung"],
            [["Öffentlicher Schlüssel", "Darf weitergegeben werden.", "Verschlüsseln"],
             ["Privater Schlüssel", "Muss geheim bleiben.", "Entschlüsseln"]],
            titel="Zwei Schlüssel"),
        t("RSA nutzt mathematische Eigenschaften von Primzahlen und modularer Arithmetik."),
        h("Warum Primzahlen?"),
        t("Zwei Primzahlen werden miteinander multipliziert. Das Produkt zu berechnen ist einfach. "
          "Aus dem Produkt die beiden ursprünglichen, sehr großen Primzahlen wiederzufinden, ist bei ausreichend "
          "großen Zahlen sehr schwierig. Darauf beruht ein wichtiger Teil der Sicherheit von RSA."),
        info("Das Schulbeispiel mit kleinen Zahlen erklärt nur das mathematische Prinzip. Es ist nicht sicher für "
             "echte vertrauliche Nachrichten. Echtes RSA verwendet sehr große Schlüssel und zusätzliche "
             "Sicherheitsverfahren."),
        merke("Öffentlich: `(n, e)` zum Verschlüsseln. Privat: `(n, d)` zum Entschlüsseln. Der private Schlüssel "
              "bleibt geheim."),
        tipp("Merke dir die Richtung: Der öffentliche Schlüssel darf jeder benutzen, der private Schlüssel bleibt "
             "beim Empfänger."),
    ],
})

# ---------------------------------------------------------------- B10
ABSCHNITTE.append({
    "id": "rsa-schluessel",
    "nr": "B10",
    "titel": "RSA-Schlüssel berechnen",
    "bloecke": [
        t("Die Schlüsselberechnung läuft immer in derselben Reihenfolge ab. Beispiel mit `p = 5` und `q = 11`."),
        steps(
            ("Primzahlen wählen", "p = 5 und q = 11. Es müssen zwei unterschiedliche Primzahlen sein."),
            ("n berechnen", "n = p · q = 5 · 11 = 55."),
            ("φ(n) berechnen", "φ(55) = (5 - 1) · (11 - 1) = 4 · 10 = 40."),
            ("e wählen", "Es muss gelten: 1 < e < φ(n) und ggT(e, φ(n)) = 1. Wir wählen e = 3."),
            ("e prüfen", "ggT(3, 40) = 1. Damit ist e geeignet."),
            ("d berechnen", "Gesucht: 3 · d mod 40 = 1. Mit dem erweiterten Euklid erhält man d = 27."),
            ("d kontrollieren", "3 · 27 = 81 und 81 mod 40 = 1. Die Kontrolle stimmt."),
            titel="Schritt für Schritt",
        ),
        tab(["Schritt", "Formel", "Ergebnis"],
            [["n", "n = p · q", "55"],
             ["φ(n)", "φ(n) = (p - 1)(q - 1)", "40"],
             ["e", "1 < e < φ(n), ggT(e, φ(n)) = 1", "3"],
             ["d", "e · d mod φ(n) = 1", "27"]],
            mono=0, titel="Übersicht"),
        formel("Öffentlicher Schlüssel: (n, e) = (55, 3)\nPrivater Schlüssel: (n, d) = (55, 27)"),
        merke("`d` ist das modulare Inverse von `e` modulo `φ(n)`, nicht modulo `n`. "
              "Die Bedingung lautet `e · d mod φ(n) = 1`."),
        achtung("Wähle p und q unterschiedlich. Wären beide gleich, wäre die Sicherheit und die Phi-Berechnung "
                "nicht wie vorgesehen."),
        tipp("Wenn e nicht passt, prüfe zuerst `ggT(e, φ(n))`. Ist er nicht 1, wähle ein anderes e."),
    ],
})

# ---------------------------------------------------------------- B11
ABSCHNITTE.append({
    "id": "rsa-nachricht",
    "nr": "B11",
    "titel": "Verschlüsseln und Entschlüsseln",
    "bloecke": [
        t("Eine Nachricht wird für das vereinfachte Rechenbeispiel als Zahl `m` dargestellt."),
        formel("Verschlüsseln: c = m^e mod n\nEntschlüsseln: m = c^d mod n"),
        tab(["Zeichen", "Bedeutung"],
            [["m", "ursprüngliche Nachricht als Zahl"],
             ["c", "verschlüsselte Nachricht (Chiffrat)"],
             ["e", "öffentlicher Exponent"],
             ["d", "privater Exponent"],
             ["n", "Produkt aus p und q"]],
            mono=0),
        steps(
            ("Schlüssel notieren", "n = 55, e = 3, d = 27. Nachricht m = 2."),
            ("Verschlüsseln", "c = 2³ mod 55 = 8 mod 55 = 8."),
            ("Chiffrat", "Die verschlüsselte Zahl ist 8."),
            ("Entschlüsseln", "m = 8²⁷ mod 55 = 2."),
            ("Ergebnis", "Die ursprüngliche Nachricht 2 kommt wieder heraus."),
            titel="Beispiel",
        ),
        merke("Verschlüsseln mit dem öffentlichen Schlüssel `(n, e)`, entschlüsseln mit dem privaten Schlüssel "
              "`(n, d)`. Das Chiffrat heißt meist `c`."),
        achtung("Die Nachricht muss als Zahl kleiner als n vorliegen. Für größere Texte werden moderne Verfahren "
                "mit zusätzlichen Schritten verwendet."),
        tipp("Bei kleinen Zahlen kannst du die Potenz zuerst ausrechnen und dann den Rest bestimmen. "
             "Bei großen Zahlen wird modular gerechnet."),
    ],
})

# ---------------------------------------------------------------- B12
ABSCHNITTE.append({
    "id": "euler-fermat",
    "nr": "B12",
    "titel": "Satz von Euler und Satz von Fermat",
    "bloecke": [
        t("**Satz von Euler:** Wenn `a` und `n` teilerfremd sind, gilt:"),
        formel("a^φ(n) ≡ 1 (mod n)", "a hoch φ(n) lässt bei Division durch n den Rest 1."),
        t("**Zusammenhang mit RSA:** Bei RSA werden e und d so gewählt, dass `e · d ≡ 1 (mod φ(n))`. "
          "Das bedeutet, es gibt eine ganze Zahl k mit:"),
        formel("e · d = 1 + k · φ(n)"),
        t("Diese Beziehung ist ein wichtiger mathematischer Grund dafür, dass die Entschlüsselung die "
          "Verschlüsselung rückgängig machen kann."),
        h("Satz von Fermat"),
        t("Für eine Primzahl `p` und eine Zahl `a`, die nicht durch `p` teilbar ist, gilt:"),
        formel("a^(p - 1) ≡ 1 (mod p)"),
        t("Der kleine Satz von Fermat ist ein Sonderfall des Satzes von Euler für Primzahlen."),
        merke("Euler: `a^φ(n) mod n = 1`, wenn a und n teilerfremd sind. Fermat: `a^(p-1) mod p = 1` für eine "
              "Primzahl p, die a nicht teilt."),
        tipp("Für die RSA-Schlüsselberechnung brauchst du vor allem die Phi-Funktion und das modulare Inverse. "
             "Euler und Fermat erklären den Hintergrund."),
    ],
})

# ---------------------------------------------------------------- B13
ABSCHNITTE.append({
    "id": "rsa-check",
    "nr": "B13",
    "titel": "RSA-Checkliste und typische Fehler",
    "bloecke": [
        t("Bei einer vollständigen RSA-Schlüsselaufgabe gehst du diese Punkte der Reihe nach durch."),
        check(
            "Zwei unterschiedliche Primzahlen p und q notieren.",
            "n = p · q berechnen.",
            "φ(n) = (p - 1) · (q - 1) berechnen.",
            "Einen Wert e mit 1 < e < φ(n) auswählen.",
            "Prüfen, ob ggT(e, φ(n)) = 1 ist.",
            "Das modulare Inverse d berechnen.",
            "Prüfen, ob e · d mod φ(n) = 1 gilt.",
            "Öffentlichen Schlüssel (n, e) angeben.",
            "Privaten Schlüssel (n, d) angeben.",
            "Falls verlangt: mit c = m^e mod n verschlüsseln.",
            "Falls verlangt: mit m = c^d mod n entschlüsseln.",
            titel="RSA – Checkliste",
        ),
        tab(["Fehler", "Richtig ist"],
            [["n und φ(n) verwechseln", "n = p · q; φ(n) = (p - 1)(q - 1)."],
             ["p und q gleich wählen", "Es werden zwei unterschiedliche Primzahlen benötigt."],
             ["e beliebig wählen", "e muss teilerfremd zu φ(n) sein."],
             ["ggT(e, n) prüfen", "Für e gilt ggT(e, φ(n)) = 1."],
             ["Inverses modulo n berechnen", "d ist das Inverse von e modulo φ(n)."],
             ["Negatives Inverses stehen lassen", "Einen passenden Rest modulo φ(n) bestimmen."],
             ["Modulo mit normaler Division verwechseln", "Entscheidend ist der Rest."],
             ["Öffentlichen und privaten Schlüssel vertauschen", "Öffentlich: (n, e); privat: (n, d)."]],
            titel="Häufige Fehler"),
        info("Wenn eine Aufgabe vollständig ist, gehören am Ende immer beide Schlüssel und – falls gefragt – "
             "Verschlüsselung und Entschlüsselung dazu."),
    ],
})

# ---------------------------------------------------------------- Fragen
FRAGEN = []

FRAGEN += [
    q("Was ist eine Primzahl?", ["Eine Zahl mit genau zwei positiven Teilern.", "Eine Zahl, die immer gerade ist.", "Eine Zahl, die durch 3 teilbar ist."], 0,
      "Grundlagen", "primzahlen", tipp="Die beiden Teiler sind 1 und die Zahl selbst.",
      erklaerung="Eine Primzahl ist größer als 1 und hat genau zwei positive Teiler."),
    q("Ist 1 eine Primzahl?", ["Ja", "Nein", "Nur bei RSA"], 1,
      "Grundlagen", "primzahlen", tipp="Zähle die positiven Teiler von 1.",
      weg="1 hat nur den Teiler 1, also nicht genau zwei Teiler.", erklaerung="1 ist keine Primzahl."),
    q("Was bedeutet Modulo?", ["Multiplikation", "Rest einer Division", "Addition"], 1,
      "Modulo", "modulo", tipp="Denk an „Rest“.",
      erklaerung="Modulo liefert den Rest, der bei einer Division übrig bleibt."),
    q("Was ist `17 mod 5`?", ["2", "3", "5"], 0,
      "Modulo", "modulo", tipp="17 = 3 · 5 + Rest.",
      weg="17 = 3 · 5 + 2. Der Rest ist 2.", erklaerung="`17 mod 5 = 2`."),
    q("Wann sind zwei Zahlen teilerfremd?", ["Wenn sie gleich groß sind.", "Wenn ihr ggT gleich 1 ist.", "Wenn beide Primzahlen sind."], 1,
      "ggT", "teilerfremd", tipp="„fremd“ bezieht sich auf gemeinsame Teiler.",
      erklaerung="Teilerfremd heißt: Der größte gemeinsame Teiler ist 1."),
    q("Was ist der ggT von 32 und 9?", ["3", "9", "1"], 2,
      "ggT", "ggt", tipp="Rechne den euklidischen Algorithmus.",
      weg="32 = 3·9 + 5; 9 = 1·5 + 4; 5 = 1·4 + 1; 4 = 4·1 + 0. Der letzte Rest ungleich 0 ist 1.",
      erklaerung="ggT(32, 9) = 1."),
    q("Wie lautet die Formel für n bei RSA?", ["n = p + q", "n = p * q", "n = p - q"], 1,
      "RSA", "rsa-schluessel", tipp="n ist das Produkt der beiden Primzahlen.",
      erklaerung="`n = p · q`."),
    q("Wie lautet die Phi-Formel bei zwei unterschiedlichen Primzahlen?", ["phi(n) = (p - 1) * (q - 1)", "phi(n) = p * q", "phi(n) = p + q"], 0,
      "Phi", "phi", tipp="Von beiden Primzahlen wird 1 abgezogen.",
      erklaerung="`φ(n) = (p - 1) · (q - 1)`."),
    q("Welche Bedingung muss e erfüllen?", ["ggT(e, phi(n)) = 1", "e = phi(n)", "e muss immer eine Primzahl sein."], 0,
      "RSA", "rsa-schluessel", tipp="e und φ(n) müssen teilerfremd sein.",
      erklaerung="e muss teilerfremd zu φ(n) sein, damit ein Inverses existiert."),
    q("Was ist das modulare Inverse?", ["Eine Zahl x, für die a * x mod m = 1 gilt.", "Eine Zahl, die immer negativ ist.", "Der größte gemeinsame Teiler."], 0,
      "Inverses", "inverses", tipp="Multipliziert mit a ergibt es modulo m den Rest 1.",
      erklaerung="Das Inverse x erfüllt `a · x mod m = 1`."),
    q("Wie lautet die Bedingung für d?", ["e + d = n", "e * d mod phi(n) = 1", "e * d = 0"], 1,
      "RSA", "rsa-schluessel", tipp="d ist das Inverse von e modulo φ(n).",
      erklaerung="`e · d mod φ(n) = 1`."),
    q("Welcher Schlüssel wird zum Verschlüsseln verwendet?", ["Privater Schlüssel", "Öffentlicher Schlüssel", "Beide müssen geheim sein."], 1,
      "RSA", "rsa-idee", tipp="Der Schlüssel, den jeder kennen darf.",
      erklaerung="Verschlüsselt wird mit dem öffentlichen Schlüssel `(n, e)`."),
    q("Welcher Schlüssel wird zum Entschlüsseln verwendet?", ["Öffentlicher Schlüssel", "Privater Schlüssel", "Kein Schlüssel"], 1,
      "RSA", "rsa-idee", tipp="Der geheime Schlüssel.",
      erklaerung="Entschlüsselt wird mit dem privaten Schlüssel `(n, d)`."),
    q("Wie lautet die Verschlüsselungsformel?", ["c = m^e mod n", "c = m^d mod n", "c = m * n"], 0,
      "Verschlüsselung", "rsa-nachricht", tipp="Verschlüsseln nutzt e.",
      erklaerung="`c = m^e mod n`."),
    q("Wie lautet die Entschlüsselungsformel?", ["m = c^e mod n", "m = c^d mod n", "m = c + n"], 1,
      "Verschlüsselung", "rsa-nachricht", tipp="Entschlüsseln nutzt d.",
      erklaerung="`m = c^d mod n`."),
    q("Was ist n, wenn p = 5 und q = 11?", ["16", "55", "40"], 1,
      "RSA", "rsa-schluessel", tipp="n = p · q.", weg="5 · 11 = 55.", erklaerung="n = 55."),
    q("Was ist phi(55), wenn p = 5 und q = 11?", ["55", "40", "16"], 1,
      "Phi", "phi", tipp="(p - 1) · (q - 1).", weg="4 · 10 = 40.", erklaerung="φ(55) = 40."),
    q("Welches Ergebnis hat `3 * 27 mod 40`?", ["0", "1", "3"], 1,
      "Inverses", "inverses", tipp="3 · 27 = 81.", weg="81 = 2 · 40 + 1.", erklaerung="Der Rest ist 1."),
    q("Was ist das modulare Inverse von 3 modulo 40?", ["13", "27", "40"], 1,
      "Inverses", "inverses", tipp="Probiere 3 · 27.", weg="3 · 27 = 81 und 81 mod 40 = 1.", erklaerung="27 ist das Inverse."),
    q("Was ist das Ergebnis der Verschlüsselung `2^3 mod 55`?", ["6", "8", "55"], 1,
      "Verschlüsselung", "rsa-nachricht", tipp="2³ = 8.", weg="8 ist kleiner als 55, der Rest bleibt 8.", erklaerung="Das Chiffrat ist 8."),
]

# ---------------------------------------------------------------- B18 einfach
FRAGEN += [
    qk("Schreibe alle positiven Teiler von 18 auf.", ["1, 2, 3, 6, 9, 18", "1,2,3,6,9,18"], "Grundlagen", "teiler",
       tipp="Probiere die Zahlen von 1 bis 18 durch.", weg="18 ist teilbar durch 1, 2, 3, 6, 9 und 18.",
       erklaerung="T(18) = {1, 2, 3, 6, 9, 18}."),
    q("Ist 17 eine Primzahl?", ["Ja, sie hat genau zwei Teiler: 1 und 17.", "Nein, sie ist durch 3 teilbar.", "Nein, sie ist gerade."], 0,
      "Grundlagen", "primzahlen", tipp="Prüfe die Teilbarkeit durch kleine Primzahlen.",
      weg="17 ist nicht durch 2, 3 oder 5 teilbar. Also bleiben nur 1 und 17.",
      erklaerung="17 ist eine Primzahl."),
    qk("Zerlege 60 in Primfaktoren.", ["2^2 * 3 * 5", "2² · 3 · 5", "2*2*3*5"], "Grundlagen", "primzahlen",
       tipp="Beginne mit 2 und teile so oft wie möglich.", weg="60 = 2 · 30 = 2 · 2 · 15 = 2 · 2 · 3 · 5.",
       erklaerung="60 = 2² · 3 · 5."),
    qk("Berechne `17 mod 5`.", ["2"], "Modulo", "modulo", tipp="Suche den Rest.",
       weg="17 = 3 · 5 + 2.", erklaerung="Der Rest ist 2."),
    qk("Berechne ggT(12, 18).", ["6"], "ggT", "ggt", tipp="Vergleiche die Teilermengen.",
       weg="Gemeinsame Teiler: 1, 2, 3, 6. Der größte ist 6.", erklaerung="ggT(12, 18) = 6."),
    q("Sind 14 und 25 teilerfremd?", ["Ja, denn ggT(14, 25) = 1.", "Nein, denn beide sind gerade.", "Nein, denn 25 ist durch 14 teilbar."], 0,
      "ggT", "teilerfremd", tipp="Berechne den ggT.",
      weg="14 = 2 · 7 und 25 = 5 · 5. Es gibt keinen gemeinsamen Teiler außer 1.",
      erklaerung="14 und 25 sind teilerfremd."),
    q("Was ist ein modulares Inverses?", ["Eine Zahl x mit a · x mod m = 1.", "Eine Zahl, die a teilt.", "Der Rest von a geteilt durch m."], 0,
      "Inverses", "inverses", tipp="Es macht die Multiplikation modulo m rückgängig.",
      erklaerung="Das Inverse x erfüllt `a · x mod m = 1`."),
]

# ---------------------------------------------------------------- B18 mittel
FRAGEN += [
    qk("Bestimme die Primfaktorzerlegung von 264.", ["2^3 * 3 * 11", "2³ · 3 · 11", "2*2*2*3*11"],
       "Primzahlen", "primzahlen", schwierigkeit=2,
       tipp="Teile zuerst mehrfach durch 2.", weg="264 = 2 · 132 = 2 · 2 · 66 = 2 · 2 · 2 · 33 = 2³ · 3 · 11.",
       erklaerung="264 = 2³ · 3 · 11."),
    qk("Berechne ggT(32, 9) mit dem euklidischen Algorithmus.", ["1"], "ggT", "ggt", schwierigkeit=2,
       tipp="Division mit Rest, bis der Rest 0 ist.",
       weg="32 = 3·9 + 5; 9 = 1·5 + 4; 5 = 1·4 + 1; 4 = 4·1 + 0. Letzter Rest ungleich 0: 1.",
       erklaerung="ggT(32, 9) = 1."),
    qk("Stelle ggT(32, 9) als Linearkombination dar.", ["1 = 2 * 32 - 7 * 9", "2*32 - 7*9", "1 = 2·32 - 7·9"],
       "Bézout", "bezout", schwierigkeit=2,
       tipp="Setze die Euklid-Zeilen rückwärts ein.",
       weg="1 = 5 - 4 = 5 - (9 - 5) = 2·5 - 9 = 2·(32 - 3·9) - 9 = 2·32 - 7·9.",
       erklaerung="Die Bézout-Koeffizienten sind 2 und -7."),
    qk("Bestimme φ(35), wenn 35 = 5 · 7.", ["24"], "Phi", "phi", schwierigkeit=2,
       tipp="(p - 1) · (q - 1).", weg="φ(35) = 4 · 6 = 24.", erklaerung="φ(35) = 24."),
    q("Ist e = 7 für φ(n) = 40 geeignet?", ["Ja, denn ggT(7, 40) = 1.", "Nein, denn 7 ist kleiner als 40.", "Nein, denn 7 ist eine Primzahl."], 0,
      "RSA", "rsa-schluessel", schwierigkeit=2, tipp="Prüfe die Teilerfremdheit.",
      weg="40 ist nicht durch 7 teilbar; ggT(7, 40) = 1.", erklaerung="e = 7 ist geeignet."),
    qk("Bestimme das modulare Inverse von 3 modulo 40.", ["27"], "Inverses", "inverses", schwierigkeit=2,
       tipp="Suche x mit 3 · x mod 40 = 1.", weg="3 · 27 = 81 = 2 · 40 + 1.", erklaerung="Das Inverse ist 27."),
    ql("Für p = 7 und q = 11 gilt: n = {{1}} und φ(n) = {{2}}.", [["77"], ["60"]], "RSA", "rsa-schluessel", schwierigkeit=2,
       tipp="n = p · q, φ(n) = (p - 1)(q - 1).", weg="n = 7 · 11 = 77; φ(77) = 6 · 10 = 60.",
       erklaerung="n = 77 und φ(n) = 60."),
]

# ---------------------------------------------------------------- B18 schwer
FRAGEN += [
    q("Welches Schlüsselpaar entsteht für p = 5, q = 11 und e = 3?",
      ["(n, e) = (55, 3) und (n, d) = (55, 27)",
       "(n, e) = (40, 3) und (n, d) = (40, 27)",
       "(n, e) = (55, 27) und (n, d) = (55, 3)"], 0,
      "RSA", "rsa-schluessel", schwierigkeit=3,
      tipp="n = 55, φ(n) = 40, d ist das Inverse von 3 modulo 40.",
      weg="3 · 27 mod 40 = 1, also d = 27. Öffentlich ist (n, e), privat (n, d).",
      erklaerung="Öffentlich (55, 3), privat (55, 27)."),
    q("Warum muss e teilerfremd zu φ(n) sein?",
      ["Damit ein modulares Inverses d existiert.", "Damit n eine Primzahl wird.", "Damit e größer als n ist."], 0,
      "RSA", "rsa-schluessel", schwierigkeit=3,
      tipp="Denk an die Bedingung für ein Inverses.",
      erklaerung="Nur bei ggT(e, φ(n)) = 1 gibt es ein d mit e · d mod φ(n) = 1."),
    qk("Verschlüssele m = 3 mit n = 55 und e = 3.", ["27"], "Verschlüsselung", "rsa-nachricht", schwierigkeit=3,
       tipp="c = m^e mod n.", weg="3³ = 27; 27 ist kleiner als 55.", erklaerung="Das Chiffrat ist 27."),
    qk("Entschlüssele c = 8 mit n = 55 und d = 27.", ["2"], "Verschlüsselung", "rsa-nachricht", schwierigkeit=3,
       tipp="m = c^d mod n.", weg="8²⁷ mod 55 = 2.", erklaerung="Die ursprüngliche Nachricht ist 2."),
    q("Wie hängen erweiterter Euklid und modulares Inverses zusammen?",
      ["Der erweiterte Euklid liefert den Koeffizienten, aus dem sich das Inverse ergibt.",
       "Beide berechnen nur den ggT, sonst gibt es keinen Zusammenhang.",
       "Das Inverse ist immer der ggT selbst."], 0,
      "Inverses", "inverses", schwierigkeit=3,
      tipp="Der erweiterte Euklid stellt den ggT als Linearkombination dar.",
      erklaerung="Aus `ggT(a, m) = x·a + y·m` folgt `x·a ≡ 1 (mod m)`; x ist das Inverse."),
    q("Wie begründet der Satz von Euler die RSA-Entschlüsselung?",
      ["Weil e · d ≡ 1 (mod φ(n)) ist, macht c^d die Potenzierung mit e rückgängig.",
       "Weil n immer eine Primzahl ist.",
       "Weil p und q addiert werden."], 0,
      "Satz von Euler", "euler-fermat", schwierigkeit=3,
      tipp="Aus e · d = 1 + k·φ(n) folgt eine Potenz, die modulo n den Rest 1 lässt.",
      weg="c^d = (m^e)^d = m^(e·d) = m^(1 + kφ(n)). Nach Euler ist m^φ(n) ≡ 1, also bleibt m übrig.",
      erklaerung="Der Satz von Euler liefert m^φ(n) ≡ 1 und damit die Rückgewinnung von m."),
]

# ---------------------------------------------------------------- Vokabeln
VOKABELN = [
    kapitel("r31", "3.1 Wichtige Begriffe", "Die Grundbegriffe der Zahlentheorie und von RSA.",
        karte("Primzahl", "Natürliche Zahl größer als 1 mit genau zwei positiven Teilern: 1 und sich selbst.", "2, 3, 5, 7, 11"),
        karte("Teiler", "Eine Zahl, durch die eine andere Zahl ohne Rest teilbar ist.", "3 ist ein Teiler von 12."),
        karte("ggT", "Größter gemeinsamer Teiler zweier Zahlen.", "ggT(12, 18) = 6"),
        karte("teilerfremd", "Zwei Zahlen, deren ggT gleich 1 ist.", "ggT(32, 9) = 1"),
        karte("Modulo", "Rest einer Division.", "17 mod 5 = 2"),
        karte("Phi-Funktion", "Gibt an, wie viele positive Zahlen bis n zu n teilerfremd sind.", "φ(8) = 4"),
        karte("Modulares Inverses", "Eine Zahl x, die bei Multiplikation mit a modulo m den Rest 1 ergibt.", "3 · 27 mod 40 = 1"),
        karte("Öffentlicher Schlüssel", "Schlüssel zum Verschlüsseln; darf weitergegeben werden.", "(n, e)"),
        karte("Privater Schlüssel", "Geheimer Schlüssel zum Entschlüsseln.", "(n, d)"),
        karte("Chiffrat", "Die verschlüsselte Nachricht.", "c = m^e mod n"),
    ),
    kapitel("r32", "3.2 Primzahlen", "Erkennen und begründen.",
        karte("Primzahl", "Größer als 1, genau zwei positive Teiler.", "17 ist prim.", "1 ist keine Primzahl."),
        karte("1", "Ist keine Primzahl, weil sie nur einen positiven Teiler hat.", "Teiler von 1: nur 1"),
        karte("Primfaktorzerlegung", "Darstellung einer Zahl als Produkt von Primzahlen.", "264 = 2³ · 3 · 11"),
    ),
    kapitel("r33", "3.3 Modulo", "Mit Resten rechnen.",
        karte("Modulo", "Betrachtet den Rest einer Division.", "17 mod 5 = 2"),
        karte("Rest", "Was bei einer Division übrig bleibt.", "17 = 3 · 5 + 2"),
        karte("Potenz modulo", "Erst potenzieren, dann den Rest bestimmen.", "3⁴ mod 5 = 81 mod 5 = 1"),
    ),
    kapitel("r34", "3.4 ggT und Euklid", "Den größten gemeinsamen Teiler finden.",
        karte("ggT", "Größte Zahl, die beide Zahlen ohne Rest teilt.", "ggT(12, 18) = 6"),
        karte("Euklidischer Algorithmus", "Wiederholte Division mit Rest bis zum Rest 0.", "32 = 3·9 + 5, 9 = 1·5 + 4, …"),
        karte("Letzter Rest", "Der letzte von 0 verschiedene Rest ist der ggT.", "Bei ggT(32, 9) ist es 1."),
        karte("Teilerfremd", "Der ggT der beiden Zahlen ist 1.", "8 und 15 sind teilerfremd."),
    ),
    kapitel("r35", "3.5 Primfaktorzerlegung", "Zahlen in Primfaktoren zerlegen.",
        karte("Primfaktor", "Ein Primzahl-Faktor einer Zahl.", "In 60 = 2² · 3 · 5 sind 2, 3 und 5 Primfaktoren."),
        karte("Vollständig", "Die Zerlegung ist fertig, wenn nur noch Primzahlen als Faktoren vorkommen.", "60 = 2 · 2 · 3 · 5"),
        karte("Potenzen", "Mehrfache Faktoren werden als Potenz geschrieben.", "2 · 2 · 2 = 2³"),
    ),
    kapitel("r36", "3.6 Eulersche Phi-Funktion", "Teilerfremde Zahlen zählen.",
        karte("phi(n)", "Anzahl der positiven Zahlen bis n, die zu n teilerfremd sind.", "φ(8) = 4", "Die teilerfremden Zahlen sind 1, 3, 5, 7."),
        karte("Phi-Formel", "Für zwei verschiedene Primzahlen p und q gilt φ(n) = (p - 1)(q - 1).", "p = 5, q = 11 → φ(55) = 40"),
        karte("n vs. phi(n)", "n = p · q, aber φ(n) = (p - 1)(q - 1).", "n = 55, φ(55) = 40"),
    ),
    kapitel("r37", "3.7 RSA-Schlüssel", "Die Schlüsselberechnung.",
        karte("p und q", "Zwei unterschiedliche Primzahlen.", "p = 5, q = 11"),
        karte("n", "Produkt der beiden Primzahlen.", "n = p · q = 55"),
        karte("φ(n)", "Phi-Wert des Moduls.", "φ(55) = 40"),
        karte("e", "Öffentlicher Exponent; teilerfremd zu φ(n).", "e = 3"),
        karte("d", "Privater Exponent; Inverses von e modulo φ(n).", "3 · 27 mod 40 = 1 → d = 27"),
        karte("Öffentlicher Schlüssel", "Wird zum Verschlüsseln verwendet.", "(n, e) = (55, 3)"),
        karte("Privater Schlüssel", "Wird zum Entschlüsseln verwendet.", "(n, d) = (55, 27)"),
    ),
    kapitel("r38", "3.8 Modulares Inverses", "Die Zahl, die modulo m zur 1 führt.",
        karte("Modulares Inverses", "x mit a · x mod m = 1.", "3 · 27 mod 40 = 1"),
        karte("Existenz", "Ein Inverses existiert genau dann, wenn ggT(a, m) = 1 ist.", "ggT(3, 40) = 1"),
        karte("Negativer Koeffizient", "Wird modulo m in den Bereich 0 bis m - 1 gebracht.", "-13 mod 40 = 27"),
    ),
    kapitel("r39", "3.9 Erweiterter Euklid und Bézout", "Den ggT als Linearkombination darstellen.",
        karte("Bézout-Satz", "ggT(a, b) = a · x + b · y.", "ggT(32, 9) = 1 = 2 · 32 - 7 · 9"),
        karte("Bézout-Koeffizienten", "Die Zahlen x und y in der Linearkombination.", "x = 2, y = -7"),
        karte("Rückwärts einsetzen", "Die Euklid-Gleichungen von unten nach oben umstellen.", "1 = 5 - 4 = 5 - (9 - 5) = …"),
    ),
    kapitel("r310", "3.10 Verschlüsseln und Entschlüsseln", "Nachrichten als Zahlen.",
        karte("c = m^e mod n", "Verschlüsselung mit dem öffentlichen Schlüssel.", "2³ mod 55 = 8"),
        karte("m = c^d mod n", "Entschlüsselung mit dem privaten Schlüssel.", "8²⁷ mod 55 = 2"),
        karte("m", "Ursprüngliche Nachricht als Zahl.", "m = 2"),
        karte("c", "Verschlüsselte Nachricht / Chiffrat.", "c = 8"),
    ),
    kapitel("r311", "3.11 Euler und Fermat", "Der mathematische Hintergrund.",
        karte("Satz von Euler", "Wenn a und n teilerfremd sind, gilt a^φ(n) ≡ 1 (mod n).", "a^φ(n) mod n = 1"),
        karte("Satz von Fermat", "Für eine Primzahl p, die a nicht teilt, gilt a^(p-1) ≡ 1 (mod p).", "a^(p-1) mod p = 1"),
        karte("Zusammenhang mit RSA", "e · d ≡ 1 (mod φ(n)) macht die Entschlüsselung zur Umkehrung.", "e · d = 1 + k · φ(n)"),
    ),
]

FORMELN = [
    {"titel": "RSA: n", "formel": "n = p · q", "erklaerung": "p und q sind zwei unterschiedliche Primzahlen."},
    {"titel": "RSA: Phi", "formel": "φ(n) = (p - 1) · (q - 1)", "erklaerung": "Gilt für zwei verschiedene Primzahlen p und q."},
    {"titel": "Wahl von e", "formel": "1 < e < φ(n) und ggT(e, φ(n)) = 1", "erklaerung": "e muss teilerfremd zu φ(n) sein."},
    {"titel": "Privater Exponent d", "formel": "e · d mod φ(n) = 1", "erklaerung": "d ist das modulare Inverse von e modulo φ(n)."},
    {"titel": "Verschlüsselung", "formel": "c = m^e mod n", "erklaerung": "Wird mit dem öffentlichen Schlüssel (n, e) berechnet."},
    {"titel": "Entschlüsselung", "formel": "m = c^d mod n", "erklaerung": "Wird mit dem privaten Schlüssel (n, d) berechnet."},
    {"titel": "Modulares Inverses", "formel": "a · x mod m = 1", "erklaerung": "Existiert genau dann, wenn ggT(a, m) = 1 ist."},
    {"titel": "Bézout", "formel": "ggT(a, b) = a · x + b · y", "erklaerung": "x und y sind die Bézout-Koeffizienten."},
    {"titel": "Satz von Euler", "formel": "a^φ(n) mod n = 1", "erklaerung": "Gilt, wenn a und n teilerfremd sind."},
    {"titel": "Satz von Fermat", "formel": "a^(p - 1) mod p = 1", "erklaerung": "Gilt für eine Primzahl p, die a nicht teilt."},
]

QUELLEN = [
    {"titel": "Eigener Aufschrieb: Teiler, Primzahlen, Modulo und RSA"},
]

CONTENT = {
    "id": "rsa",
    "titel": "RSA & Zahlentheorie",
    "untertitel": "Teiler, Primzahlen, Modulo und der RSA-Algorithmus",
    "fach": "Mathematik",
    "icon": "🔐",
    "farbe": "#0f766e",
    "prioritaet": 1,
    "abschnitte": ABSCHNITTE,
    "fragen": FRAGEN,
    "vokabeln": VOKABELN,
    "formeln": FORMELN,
    "quellen": QUELLEN,
}
