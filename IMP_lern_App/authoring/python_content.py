# -*- coding: utf-8 -*-
"""Inhalt Python – Abschnitte, Aufgaben, Vokabeln und Formeln."""

from common import (
    t, h, li, tab, code, merke, achtung, tipp, info, fehler, steps, formel,
    check, svg_block, q, qk, ql, qr, karte, kapitel,
)

ABSCHNITTE = []

# ---------------------------------------------------------------- A1
ABSCHNITTE.append({
    "id": "was-ist-python",
    "nr": "A1",
    "titel": "Was ist Python?",
    "bloecke": [
        t("Python ist eine **Programmiersprache**. Mit ihr gibst du dem Computer genaue Anweisungen. "
          "Python arbeitet diese Anweisungen der Reihe nach ab – grundsätzlich von oben nach unten."),
        t("Ein Programm besteht aus **Befehlen**. Jeder Befehl erfüllt eine kleine Aufgabe:"),
        li("einen Wert speichern", "etwas berechnen", "eine Nachricht ausgeben",
           "eine Entscheidung treffen", "etwas mehrfach wiederholen"),
        code("zahl = 4\nzahl = zahl + 3\nprint(zahl)", ausgabe="7", titel="Erstes Programm"),
        steps(
            ("Wert speichern", "In der Variable `zahl` wird zuerst die 4 gespeichert."),
            ("Rechnen", "Danach berechnet Python `4 + 3`."),
            ("Ergebnis speichern", "Die 7 wird wieder in `zahl` gespeichert."),
            ("Ausgeben", "`print(zahl)` zeigt den Wert 7 auf dem Bildschirm."),
            titel="Was passiert hier?",
        ),
        merke("Python führt die Zeilen nacheinander aus. Eine spätere Zuweisung kann einen früheren Wert überschreiben."),
        tipp("Probiere kleine Programme am besten Zeile für Zeile aus. Ändere eine Zahl und beobachte, wie sich die Ausgabe verändert."),
    ],
})

# ---------------------------------------------------------------- A2
ABSCHNITTE.append({
    "id": "variablen",
    "nr": "A2",
    "titel": "Variablen und Datentypen",
    "bloecke": [
        t("Eine **Variable** ist ein benannter Speicherplatz. In ihr wird ein Wert gespeichert. "
          "Der Name hilft dir, den Wert später wiederzuverwenden."),
        code('alter = 16\nname = "Lea"\ntemperatur = 18.5\nbestanden = True', titel="Vier Variablen"),
        tab(["Datentyp", "Bedeutung", "Beispiel", "Erklärung"],
            [["int", "Ganze Zahl", "16", "Zahl ohne Nachkommastellen"],
             ["float", "Kommazahl", "18.5", "Zahl mit Nachkommastellen; in Python mit Punkt"],
             ["str", "Text", '"Lea"', "Text steht in Anführungszeichen"],
             ["bool", "Wahrheitswert", "True / False", "Kann nur wahr oder falsch sein"]],
            titel="Die wichtigsten Datentypen", mono=[0]),
        t("Mit `type()` kannst du den Datentyp eines Wertes prüfen:"),
        code("print(type(16))\nprint(type(18.5))\nprint(type(\"Lea\"))\nprint(type(True))",
             ausgabe="<class 'int'>\n<class 'float'>\n<class 'str'>\n<class 'bool'>"),
        h("Zuweisung und Vergleich"),
        code("zahl = 5\nprint(zahl == 5)", ausgabe="True"),
        achtung("`=` speichert einen Wert. `==` prüft, ob zwei Werte gleich sind. "
                "`zahl = 5` weist zu, `zahl == 5` vergleicht."),
        tipp("Namen von Variablen schreibt man in Python klein, Wörter werden mit `_` verbunden: `anzahl_punkte`."),
    ],
})

# ---------------------------------------------------------------- A3
ABSCHNITTE.append({
    "id": "eingabe-ausgabe",
    "nr": "A3",
    "titel": "Eingaben und Ausgaben",
    "bloecke": [
        t("Mit `input()` fragt ein Programm eine Eingabe ab. Das Programm wartet, bis etwas eingetippt "
          "und mit Enter bestätigt wurde. **Wichtig:** `input()` liefert immer Text (`str`)."),
        code('name = input("Wie heißt du? ")\nprint("Hallo", name)',
             ausgabe='Eingabe: Mia\nAusgabe: Hallo Mia', titel="Begrüßung"),
        t("Wenn du mit einer Eingabe rechnen möchtest, musst du sie umwandeln:"),
        code('alter = int(input("Wie alt bist du? "))\nprint(alter + 1)',
             ausgabe='Eingabe: 16\nAusgabe: 17', titel="Zahl abfragen"),
        tab(["Befehl", "Bedeutung"],
            [["input()", "Fragt eine Eingabe ab; Ergebnis ist immer Text."],
             ["int()", "Wandelt einen passenden Wert in eine ganze Zahl um."],
             ["float()", "Wandelt einen passenden Wert in eine Kommazahl um."],
             ["str()", "Wandelt einen Wert in Text um."],
             ["print()", "Gibt etwas auf dem Bildschirm aus."]],
            mono=0, titel="Ein- und Ausgabe"),
        code('preis = float(input("Preis: "))\nprint(preis * 2)',
             ausgabe='Eingabe: 2.5\nAusgabe: 5.0'),
        merke("`input()` liefert Text. Für Rechnungen brauchst du `int(input(...))` oder `float(input(...))`."),
        fehler("Wer `input()` direkt addiert, erhält eine Fehlermeldung. `\"16\" + 1` funktioniert nicht, "
               "`int(\"16\") + 1` schon."),
    ],
})

# ---------------------------------------------------------------- A4
ABSCHNITTE.append({
    "id": "formatierung",
    "nr": "A4",
    "titel": "Ausgaben formatieren",
    "bloecke": [
        t("Ein **f-String** ist ein Text mit einem `f` direkt vor dem Anführungszeichen. "
          "In geschweiften Klammern kannst du Variablen oder kleine Rechnungen einsetzen."),
        code('name = "Lea"\nalter = 16\nprint(f"{name} ist {alter} Jahre alt.")',
             ausgabe="Lea ist 16 Jahre alt.", titel="f-String"),
        code("preis = 2.5\nprint(f\"{preis:.2f}\")", ausgabe="2.50",
             titel="Nachkommastellen begrenzen"),
        tab(["Schreibweise", "Bedeutung"],
            [[":.2f", "Genau zwei Nachkommastellen."],
             [":<10", "Mindestens 10 Zeichen breit, linksbündig."],
             [">8", "Mindestens 8 Zeichen breit, rechtsbündig (mit Doppelpunkt: `:>8`)."],
             [":^10", "Mindestens 10 Zeichen breit, zentriert."]],
            mono=0, titel="f-String-Formatierung"),
        h("Mehrere Werte in print()"),
        code('print("2026", "12", "13", sep="-")\nprint("Hallo", end=" ")\nprint("Lea")',
             ausgabe="2026-12-13\nHallo Lea", titel="sep und end"),
        t("`sep` legt das Trennzeichen zwischen Werten fest. `end` bestimmt, was am Ende der Ausgabe steht. "
          "Normalerweise beginnt die nächste Ausgabe in einer neuen Zeile."),
        h("Sonderzeichen"),
        tab(["Schreibweise", "Bedeutung", "Beispiel"],
            [["\\n", "Zeilenumbruch", 'print("Hallo\\nWelt")'],
             ["\\t", "Tabulator / größerer Abstand", 'print("Name\\tAlter")'],
             ["\\\\", "Ein einzelner Backslash", 'print("C:\\\\Python")'],
             ["\\\"", "Doppeltes Anführungszeichen", 'print("Er sagt: \\"Hi\\"")'],
             ["\\'", "Einfaches Anführungszeichen", "print('Das ist: \\'Hallo\\'')"],
             ["\\r", "Wagenrücklauf", "im Schulalltag selten nötig"],
             ["\\b", "Rückschritt", "im Schulalltag selten nötig"]],
            mono=0, titel="Escape-Sequenzen"),
        merke("`\\n` erzeugt einen Zeilenumbruch. Sollen wirklich die Zeichen Backslash und n erscheinen, schreibst du `\\\\n`."),
    ],
})

# ---------------------------------------------------------------- A5
ABSCHNITTE.append({
    "id": "rechenzeichen",
    "nr": "A5",
    "titel": "Rechenzeichen und Modulo",
    "bloecke": [
        tab(["Zeichen", "Bedeutung", "Beispiel", "Ergebnis"],
            [["+", "Addition", "4 + 3", "7"],
             ["-", "Subtraktion", "8 - 3", "5"],
             ["*", "Multiplikation", "4 * 3", "12"],
             ["/", "Division", "7 / 2", "3.5"],
             ["//", "Ganzzahldivision", "7 // 2", "3"],
             ["%", "Modulo (Rest)", "7 % 2", "1"],
             ["**", "Potenz", "2 ** 3", "8"]],
            mono=0, titel="Rechenoperatoren"),
        t("**Modulo** ist besonders wichtig: `10 % 3` ergibt 1, denn 10 geteilt durch 3 ist 3 Rest 1. "
          "Der Rest ist das Ergebnis."),
        tab(["Rechnung", "Ergebnis", "Bedeutung"],
            [["8 % 2", "0", "8 ist durch 2 teilbar."],
             ["9 % 2", "1", "9 ist nicht durch 2 teilbar."],
             ["15 % 5", "0", "15 ist durch 5 teilbar."],
             ["17 % 5", "2", "17 geteilt durch 5 ergibt 3 Rest 2."]],
            mono=0, titel="Modulo-Beispiele"),
        code("zahl = 17\nteiler = 5\nprint(zahl % teiler)", ausgabe="2"),
        t("Für Primzahlen ist diese Prüfung zentral. Gilt `zahl % teiler == 0`, dann ist `zahl` ohne Rest "
          "durch `teiler` teilbar."),
        merke("`//` lässt die Nachkommastellen weg. `%` liefert den Rest einer Division. Beides ist nicht dasselbe wie `/`."),
        tipp("Bei `10 // 3` kommt 3 heraus, bei `10 % 3` die 1. Zusammen gilt: `10 = 3 * 3 + 1`."),
    ],
})

# ---------------------------------------------------------------- A6
ABSCHNITTE.append({
    "id": "vergleiche",
    "nr": "A6",
    "titel": "Vergleiche und logische Verknüpfungen",
    "bloecke": [
        t("Ein Vergleich ergibt immer einen **Wahrheitswert**: `True` oder `False`."),
        tab(["Vergleich", "Bedeutung"],
            [["==", "gleich"], ["!=", "ungleich"], ["<", "kleiner als"],
             [">", "größer als"], ["<=", "kleiner oder gleich"], [">=", "größer oder gleich"]],
            mono=0),
        code("print(5 == 5)\nprint(5 != 5)\nprint(3 < 8)\nprint(8 >= 8)",
             ausgabe="True\nFalse\nTrue\nTrue"),
        h("Bedingungen verbinden"),
        tab(["Befehl", "Bedeutung", "Beispiel"],
            [["and", "UND: Beide Bedingungen müssen wahr sein.", "alter >= 16 and alter < 18"],
             ["or", "ODER: Mindestens eine Bedingung muss wahr sein.", "note == 1 or note == 2"],
             ["not", "NICHT: Kehrt True und False um.", "not bestanden"]],
            mono=0),
        code("alter = 16\nprint(alter >= 16 and alter < 18)\nprint(alter == 15 or alter == 16)\nprint(not True)",
             ausgabe="True\nTrue\nFalse"),
        merke("`and` verlangt beides, `or` verlangt mindestens eines, `not` dreht den Wahrheitswert um."),
        achtung("Verwechsle `=` (Zuweisung) nicht mit `==` (Vergleich). In einer `if`-Bedingung wird fast immer `==` gebraucht."),
    ],
})

# ---------------------------------------------------------------- A7
ABSCHNITTE.append({
    "id": "bedingungen",
    "nr": "A7",
    "titel": "Bedingungen: if, elif, else",
    "bloecke": [
        t("Mit Bedingungen trifft ein Programm eine Entscheidung. Je nachdem, ob eine Bedingung wahr oder "
          "falsch ist, wird ein anderer Teil ausgeführt."),
        code("if bedingung:\n    anweisung\nelif weitere_bedingung:\n    anweisung\nelse:\n    anweisung",
             titel="Grundform"),
        li("**if** – wenn die Bedingung wahr ist, wird der eingerückte Block ausgeführt.",
           "**elif** – sonst, wenn diese weitere Bedingung wahr ist.",
           "**else** – in allen übrigen Fällen.",
           "Der Doppelpunkt `:` kündigt den Block an.",
           "Die Einrückung zeigt, welche Zeilen zum Block gehören."),
        code('punkte = 75\n\nif punkte >= 90:\n    print("Sehr gut")\nelif punkte >= 50:\n    print("Bestanden")\nelse:\n    print("Nicht bestanden")',
             ausgabe="Bestanden", titel="Notenbeispiel"),
        steps(
            ("Erste Prüfung", "`75 >= 90` ist falsch."),
            ("Zweite Prüfung", "`75 >= 50` ist wahr."),
            ("Ausgabe", "Deshalb erscheint „Bestanden“. Der else-Teil wird nicht mehr ausgeführt."),
            titel="Warum kommt „Bestanden“?",
        ),
        achtung("Nach `if`, `elif` und `else` steht ein Doppelpunkt. Die zugehörigen Zeilen müssen eingerückt sein – "
                "üblich sind vier Leerzeichen."),
        fehler("Ohne Einrückung gehört die Zeile nicht zum Block. Dann passiert entweder etwas anderes als gedacht "
               "oder Python meldet einen `IndentationError`."),
        tipp("Prüfe die Bedingungen von oben nach unten. Sobald eine Bedingung wahr ist, werden alle weiteren "
             "`elif`- und `else`-Teile übersprungen."),
    ],
})

# ---------------------------------------------------------------- A8
ABSCHNITTE.append({
    "id": "schleifen",
    "nr": "A8",
    "titel": "Schleifen: for und while",
    "bloecke": [
        t("Eine **Schleife** wiederholt einen Programmteil. So musst du dieselbe Anweisung nicht mehrfach schreiben. "
          "Es gibt vor allem `for`- und `while`-Schleifen."),
        code("for zahl in range(1, 4):\n    print(zahl)", ausgabe="1\n2\n3", titel="for-Schleife"),
        steps(
            ("Bereich erzeugen", "`range(1, 4)` liefert 1, 2 und 3."),
            ("Erster Durchlauf", "`zahl` erhält den Wert 1. Der eingerückte Code wird ausgeführt."),
            ("Nächster Wert", "`zahl` erhält 2, danach 3. Jedes Mal läuft der Block erneut."),
            ("Ende", "Nach dem letzten Wert endet die Schleife."),
            titel="Ablauf der for-Schleife",
        ),
        tab(["Schreibweise", "Zahlenfolge", "Erklärung"],
            [["range(5)", "0, 1, 2, 3, 4", "Startet bei 0 und stoppt vor 5."],
             ["range(2, 7)", "2, 3, 4, 5, 6", "Start bei 2, Ende vor 7."],
             ["range(2, 10, 2)", "2, 4, 6, 8", "Start 2, Ende vor 10, Schrittweite 2."],
             ["range(10, 0, -1)", "10, 9, 8, …, 1", "Zählt rückwärts und stoppt vor 0."],
             ["range(1, 11)", "1, 2, …, 10", "Zählt von 1 bis einschließlich 10."]],
            mono=0, titel="range() verstehen"),
        merke("Der Endwert von `range()` wird **nicht** mitgezählt. Für 1 bis einschließlich N schreibst du `range(1, N + 1)`."),
        code("zahl = 1\n\nwhile zahl <= 3:\n    print(zahl)\n    zahl = zahl + 1",
             ausgabe="1\n2\n3", titel="while-Schleife"),
        t("Die `while`-Schleife prüft die Bedingung **vor** jedem Durchlauf. Wird `zahl` im Block erhöht, endet die "
          "Schleife, sobald `zahl <= 3` falsch ist."),
        achtung("Ändert sich die Bedingung nie, entsteht eine **Endlosschleife**. Prüfe, ob eine wichtige Variable "
                "im Schleifenblock passend verändert wird."),
        h("break und continue"),
        code("for zahl in range(10):\n    if zahl == 3:\n        break\n    print(zahl)",
             ausgabe="0\n1\n2", titel="break"),
        code("for zahl in range(5):\n    if zahl == 2:\n        continue\n    print(zahl)",
             ausgabe="0\n1\n3\n4", titel="continue"),
        t("`break` beendet die Schleife sofort. `continue` überspringt nur den Rest des aktuellen Durchlaufs "
          "und macht mit dem nächsten Wert weiter."),
        h("Verschachtelte Schleifen"),
        t("Eine Schleife kann in einer anderen Schleife stehen. Die äußere Schleife startet einen Durchlauf; "
          "die innere wird dabei vollständig ausgeführt. Danach geht es mit dem nächsten äußeren Wert weiter. "
          "Die innere Schleife ist stärker eingerückt. Das Sieb des Eratosthenes nutzt genau dieses Muster."),
        tipp("Wenn du eine Schleife liest, notiere für jeden Durchlauf die Werte der Variablen. So siehst du sofort, "
             "wie oft wiederholt wird und wann die Schleife endet."),
    ],
})

# ---------------------------------------------------------------- A9
ABSCHNITTE.append({
    "id": "listen",
    "nr": "A9",
    "titel": "Listen",
    "bloecke": [
        t("Eine **Liste** speichert mehrere Werte in einer bestimmten Reihenfolge. "
          "Jedes Element hat einen **Index** – also eine Position. Python beginnt beim Zählen bei 0."),
        code("zahlen = [4, 7, 2, 9]", titel="Eine Liste"),
        tab(["Index", "0", "1", "2", "3"],
            [["Element", "4", "7", "2", "9"]], titel="Index und Wert"),
        code("print(zahlen[0])\nprint(zahlen[2])", ausgabe="4\n2"),
        tab(["Befehl", "Bedeutung", "Beispiel / Ergebnis"],
            [["liste = []", "Erstellt eine leere Liste.", "zahlen = []"],
             ["liste.append(wert)", "Fügt einen Wert am Ende hinzu.", "zahlen.append(5)"],
             ["liste.remove(wert)", "Entfernt das erste passende Element.", "zahlen.remove(7)"],
             ["liste.pop()", "Entfernt das letzte Element und gibt es zurück.", "zahlen.pop()"],
             ["len(liste)", "Gibt die Anzahl der Elemente zurück.", "len([4, 7, 2]) ergibt 3"],
             ["liste[index]", "Greift auf ein Element zu.", "zahlen[0] ist das erste Element."],
             ["liste[index] = wert", "Ersetzt ein Element.", "zahlen[1] = 10"],
             ["for x in liste:", "Geht alle Elemente durch.", "gibt jedes Element aus."]],
            mono=0, titel="Wichtige Listenbefehle"),
        code("zahlen = [4, 7, 2]\nzahlen.append(5)\nzahlen[1] = 10\nprint(zahlen)",
             ausgabe="[4, 10, 2, 5]", titel="Liste verändern"),
        code("zahlen = [4, 7, 2]\n\nfor zahl in zahlen:\n    print(zahl)",
             ausgabe="4\n7\n2", titel="Liste durchlaufen"),
        merke("Das erste Element hat den Index 0. Das letzte Element einer Liste mit `n` Elementen hat den Index `n - 1`."),
        achtung("`zahlen[3]` bei einer Liste mit drei Elementen führt zu einem `IndexError`. Gültig sind hier nur 0, 1 und 2."),
        tipp("`append()` hängt hinten an, `remove()` sucht nach dem Wert, `pop()` nimmt das letzte Element weg. "
             "Diese drei verändern die Liste."),
    ],
})

# ---------------------------------------------------------------- A10
ABSCHNITTE.append({
    "id": "funktionen",
    "nr": "A10",
    "titel": "Funktionen",
    "bloecke": [
        t("Eine **Funktion** ist ein eigener, benannter Programmbaustein. Sie bündelt Anweisungen, "
          "die du später immer wieder aufrufen kannst."),
        code("def addiere(a, b):\n    ergebnis = a + b\n    return ergebnis\n\nsumme = addiere(3, 4)\nprint(summe)",
             ausgabe="7", titel="Funktion mit return"),
        li("`def` beginnt eine Funktionsdefinition.",
           "`addiere` ist der Name der Funktion.",
           "`a` und `b` sind **Parameter**. Sie nehmen beim Aufruf Werte entgegen.",
           "`return` gibt das Ergebnis an die Stelle zurück, an der die Funktion aufgerufen wurde.",
           "`addiere(3, 4)` ist der **Funktionsaufruf**."),
        h("print und return sind nicht dasselbe"),
        tab(["Befehl", "Wirkung"],
            [["print()", "Zeigt etwas auf dem Bildschirm an."],
             ["return", "Gibt einen Wert aus der Funktion zurück, mit dem das Programm weiterrechnen kann."]],
            mono=0),
        code("def verdoppeln(x):\n    return x * 2\n\nprint(verdoppeln(5) + 1)",
             ausgabe="11", titel="Mit dem Rückgabewert weiterrechnen"),
        merke("Eine Funktion ohne `return` gibt `None` zurück. Willst du das Ergebnis später verwenden, brauchst du `return`."),
        tipp("Der Name der Funktion sollte beschreiben, was sie tut: `berechne_durchschnitt` ist besser als `f1`."),
    ],
})

# ---------------------------------------------------------------- A11
ABSCHNITTE.append({
    "id": "befehle",
    "nr": "A11",
    "titel": "Wichtige Python-Befehle",
    "bloecke": [
        t("Diese Übersicht ist zum Nachschlagen gedacht. Du musst nicht alles auswendig können – "
          "wichtig ist, dass du die Befehle in einem Programm erkennst und ihre Wirkung erklären kannst."),
        tab(["Befehl / Zeichen", "Bedeutung", "Beispiel"],
            [["print(...)", "Gibt etwas auf dem Bildschirm aus.", 'print("Hallo")'],
             ["input(...)", "Fragt eine Eingabe ab; liefert Text.", 'name = input("Name? ")'],
             ["int(...)", "Wandelt einen passenden Wert in eine ganze Zahl um.", 'int("12") ergibt 12'],
             ["float(...)", "Wandelt einen passenden Wert in eine Kommazahl um.", 'float("2.5") ergibt 2.5'],
             ["str(...)", "Wandelt einen Wert in Text um.", 'str(12) ergibt "12"'],
             ["type(...)", "Zeigt den Datentyp eines Wertes an.", "type(12)"],
             ["len(...)", "Zählt Elemente einer Liste oder Zeichen eines Textes.", "len([2, 3, 5]) ergibt 3"],
             ["range(...)", "Erzeugt eine Zahlenfolge für Schleifen.", "range(3) liefert 0, 1, 2"],
             ["append(...)", "Fügt ein Element am Listenende hinzu.", "zahlen.append(8)"],
             ["remove(...)", "Entfernt ein passendes Element aus einer Liste.", "zahlen.remove(8)"],
             ["pop()", "Entfernt das letzte Element und gibt es zurück.", "zahlen.pop()"],
             ["sum(...)", "Addiert Zahlen einer Liste.", "sum([2, 3, 4]) ergibt 9"],
             ["max(...)", "Liefert den größten Wert.", "max([2, 8, 4]) ergibt 8"],
             ["min(...)", "Liefert den kleinsten Wert.", "min([2, 8, 4]) ergibt 2"],
             ["round(...)", "Rundet eine Zahl.", "round(2.678, 2) ergibt 2.68"],
             ["def", "Beginnt eine Funktion.", "def addiere(a, b):"],
             ["return", "Gibt einen Wert aus einer Funktion zurück.", "return a + b"],
             ["if", "Prüft eine Bedingung.", "if zahl > 0:"],
             ["elif", "Prüft eine weitere Bedingung, wenn die vorherige falsch war.", "elif zahl == 0:"],
             ["else", "Führt den übrigen Fall aus.", "else:"],
             ["for", "Beginnt eine Schleife über Werte.", "for x in zahlen:"],
             ["while", "Wiederholt, solange eine Bedingung wahr ist.", "while x < 5:"],
             ["break", "Beendet die Schleife sofort.", "if x == 3: break"],
             ["continue", "Überspringt den Rest des aktuellen Durchlaufs.", "if x == 3: continue"],
             ["True / False", "Wahrheitswerte.", "ist_primzahl = True"],
             ["and / or / not", "Logische Verknüpfungen.", "x > 0 and x < 10"],
             ["% / // / **", "Rest, Ganzzahldivision, Potenz.", "10 % 3, 10 // 3, 2 ** 3"]],
            mono=0, titel="Befehlsübersicht"),
        merke("Befehle mit Klammern sind Funktionsaufrufe: `print(...)`, `len(...)`, `append(...)`. "
              "Vergiss die Klammern nicht."),
        tipp("Die vollständige Liste findest du jederzeit im Bereich **Nachschlagen** – dort kannst du direkt nach einem Befehl suchen."),
    ],
})

# ---------------------------------------------------------------- A12
ABSCHNITTE.append({
    "id": "programme-lesen",
    "nr": "A12",
    "titel": "Programme lesen und Durchschnitt berechnen",
    "bloecke": [
        t("In einer Klassenarbeit ist oft ein Programm vorgegeben. Du sollst erklären, was es macht, "
          "welche Werte entstehen oder welche Ausgabe erscheint. Gehe dabei systematisch vor."),
        steps(
            ("Ganz lesen", "Lies zuerst das ganze Programm, ohne sofort zu rechnen."),
            ("Variablen markieren", "Notiere alle Variablen und Listen."),
            ("Veränderungen finden", "Prüfe, wo Werte gespeichert oder verändert werden."),
            ("Bedingungen markieren", "Suche `if`, `elif` und `else`."),
            ("Schleifen markieren", "Suche `for` und `while`."),
            ("Einrückung beachten", "Achte genau darauf, welche Zeilen zu welchem Block gehören."),
            ("Durchgehen", "Arbeite den Code von oben nach unten durch."),
            ("Werte notieren", "Schreibe nach jedem wichtigen Schritt die aktuellen Werte auf."),
            ("Ausgabe bestimmen", "Ermittle erst am Ende die Ausgabe."),
            titel="So gehst du vor",
        ),
        code("summe = 0\nfor zahl in range(1, 4):\n    summe = summe + zahl\nprint(summe)",
             ausgabe="6", titel="Summe mit Schleife"),
        tab(["Schritt", "zahl", "summe"],
            [["Start", "–", "0"],
             ["1. Durchlauf", "1", "1"],
             ["2. Durchlauf", "2", "3"],
             ["3. Durchlauf", "3", "6"]],
            titel="Wertetabelle"),
        h("Durchschnitt berechnen"),
        code("werte = [2, 3, 4]\nsumme = sum(werte)\nanzahl = len(werte)\ndurchschnitt = summe / anzahl\nprint(f\"Durchschnitt: {durchschnitt:.2f}\")",
             ausgabe="Durchschnitt: 3.00", titel="Durchschnitt"),
        steps(
            "Werte in einer Liste speichern.",
            "Mit `sum(werte)` die Summe berechnen.",
            "Mit `len(werte)` die Anzahl bestimmen.",
            "Summe durch Anzahl teilen.",
            "Mit `print()` das Ergebnis anzeigen.",
            titel="Vorgehen",
        ),
        achtung("Eine leere Liste hat 0 Elemente. Eine Division durch 0 ist nicht erlaubt. Prüfe vorher mit "
                "`if len(werte) > 0:`."),
        code("werte = []\n\nif len(werte) > 0:\n    durchschnitt = sum(werte) / len(werte)\n    print(durchschnitt)\nelse:\n    print(\"Keine Werte vorhanden\")",
             ausgabe="Keine Werte vorhanden", titel="Sichere Variante"),
        tipp("Eine Wertetabelle ist dein wichtigstes Hilfsmittel. Sie zwingt dich, jeden Durchlauf einzeln zu prüfen."),
    ],
})

# ---------------------------------------------------------------- A13
ABSCHNITTE.append({
    "id": "fehler",
    "nr": "A13",
    "titel": "Typische Fehler und Lücken ergänzen",
    "bloecke": [
        tab(["Fehler", "Warum falsch?", "Richtig"],
            [["`range(N)`", "N wird nicht mitgezählt.", "`range(N + 1)`, wenn N dabei sein soll."],
             ["`input()` direkt zum Rechnen", "`input()` liefert Text.", "`int(input(...))` oder `float(input(...))`."],
             ["Index 1 für das erste Element", "Python beginnt bei Index 0.", "`liste[0]`"],
             ["`=` statt `==` beim Vergleichen", "`=` speichert, `==` vergleicht.", "`if zahl == 5:`"],
             ["Doppelpunkt vergessen", "Der Block wird nicht eingeleitet.", "`if ...:`, `for ...:`, `while ...:`, `def ...:`"],
             ["Einrückung falsch", "Python erkennt den Block nicht.", "Zugehörige Zeilen einrücken."],
             ["while-Wert nicht verändern", "Die Schleife kann endlos laufen.", "Die Bedingung muss irgendwann falsch werden können."],
             ["append ohne Klammern", "append ist ein Funktionsaufruf.", "`liste.append(wert)`"],
             ["0 und 1 als Primzahlen", "Beide sind keine Primzahlen.", "Beide auf `False` setzen."],
             ["Beim Sieb die Zahl selbst streichen", "Die Zahl soll als Primzahl bleiben.", "Mit `zahl * 2` beginnen."]],
            mono=0, titel="Fehler vermeiden"),
        h("Fehlende Programmteile ergänzen"),
        steps(
            "Lies die Zeile vor der Lücke.",
            "Lies die Zeile nach der Lücke.",
            "Überlege, welche Aufgabe an dieser Stelle erfüllt werden muss.",
            "Prüfe: Wird ein Wert gespeichert, etwas ausgegeben, eine Bedingung geprüft oder eine Wiederholung gestartet?",
            "Achte auf Klammern, Doppelpunkte und Einrückung.",
            titel="So findest du die Lücke",
        ),
        code("zahlen = [2, 4, 6]\nzahlen.________(8)\nprint(zahlen)", titel="Welcher Befehl fehlt?"),
        t("Gesucht ist `append`. Der vollständige Code lautet:"),
        code("zahlen = [2, 4, 6]\nzahlen.append(8)\nprint(zahlen)", ausgabe="[2, 4, 6, 8]"),
        merke("Erst die Umgebung lesen, dann den fehlenden Befehl bestimmen. Die Zeile davor und die Zeile danach "
              "verraten meistens, was an der Lücke passieren muss."),
        tipp("Wenn eine Liste erweitert wird, passt `append`. Wenn eine Zahl ausgegeben wird, passt `print`. "
             "Wenn etwas wiederholt wird, fehlt vermutlich `for` oder `while`."),
    ],
})

# ---------------------------------------------------------------- A14
ABSCHNITTE.append({
    "id": "pixel",
    "nr": "A14",
    "titel": "Pixel und horizontal spiegeln",
    "bloecke": [
        t("Ein digitales Bild ist ein Raster aus vielen kleinen Bildpunkten. Diese heißen **Pixel**. "
          "Jeder Pixel besitzt eine Farbe."),
        li("**x** beschreibt die waagerechte Position.",
           "**y** beschreibt die senkrechte Position.",
           "Der Punkt links oben hat die Koordinaten `(0, 0)`.",
           "x wird nach rechts größer.",
           "y wird nach unten größer."),
        svg_block(
            """<svg viewBox="0 0 340 190" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Raster mit gespiegelten Pixeln">
<g font-family="ui-monospace, monospace" font-size="11" fill="currentColor">
<text x="34" y="18">0</text><text x="60" y="18">1</text><text x="86" y="18">2</text><text x="112" y="18">3</text><text x="138" y="18">4</text><text x="164" y="18">5</text><text x="190" y="18">6</text><text x="216" y="18">7</text><text x="242" y="18">8</text><text x="268" y="18">9</text>
</g>
<g stroke="currentColor" stroke-opacity="0.22" stroke-width="1">
<rect x="26" y="26" width="260" height="104" fill="none"/>
<path d="M26 26h260M26 52h260M26 78h260M26 104h260M26 130h260M26 26v104M52 26v104M78 26v104M104 26v104M130 26v104M156 26v104M182 26v104M208 26v104M234 26v104M260 26v104M286 26v104"/>
</g>
<rect x="78" y="52" width="26" height="26" fill="#ef4444" opacity="0.85"/>
<rect x="208" y="52" width="26" height="26" fill="#2563eb" opacity="0.85"/>
<g font-family="ui-monospace, monospace" font-size="11" fill="#ef4444"><text x="68" y="150">x = 2</text></g>
<g font-family="ui-monospace, monospace" font-size="11" fill="#2563eb"><text x="192" y="150">x_neu = 7</text></g>
<path d="M108 65 C 145 35, 175 35, 204 65" fill="none" stroke="currentColor" stroke-opacity="0.55" stroke-dasharray="4 4"/>
<text x="26" y="176" font-family="system-ui, sans-serif" font-size="11" fill="currentColor" opacity="0.75">Breite 10 · y bleibt gleich · x_neu = Breite − 1 − x</text>
</svg>""",
            titel="Horizontal spiegeln",
            text="Der rote Pixel bei x = 2 wandert bei einer Breite von 10 auf die Position 7. Aus y wird nichts verändert.",
        ),
        t("Die **Breite** ist die Anzahl der Pixel in waagerechter Richtung, die **Höhe** die Anzahl in senkrechter "
          "Richtung. Bei einer Breite von 100 sind die x-Positionen 0 bis 99 möglich."),
        formel("x_neu = Breite - 1 - x", "Die y-Position bleibt beim horizontalen Spiegeln unverändert: `y_neu = y`."),
        t("Warum `Breite - 1`? Weil die Positionen bei 0 beginnen. Bei 100 Pixeln ist die letzte Position 99 und nicht 100."),
        tab(["Breite", "x", "Rechnung", "x_neu"],
            [["100", "0", "100 - 1 - 0", "99"],
             ["100", "20", "100 - 1 - 20", "79"],
             ["100", "99", "100 - 1 - 99", "0"],
             ["80", "20", "80 - 1 - 20", "59"]],
            mono=0, titel="Beispiele"),
        steps(
            ("Breite notieren", "Zum Beispiel `Breite = 80`."),
            ("x einsetzen", "`x_neu = 80 - 1 - x`."),
            ("Ausrechnen", "Für x = 20 ergibt sich `x_neu = 59`."),
            ("Kontrolle", "Die Spiegelung muss zwischen 0 und Breite - 1 liegen."),
            titel="So rechnest du",
        ),
        merke("Beim horizontalen Spiegeln bleibt y gleich. Nur x wird ersetzt: "
              "`x_neu = Breite - 1 - x`."),
        achtung("Nicht mit `Breite - x` rechnen. Die Positionen beginnen bei 0, deshalb muss die 1 abgezogen werden."),
    ],
})

# ---------------------------------------------------------------- A15
ABSCHNITTE.append({
    "id": "sieb",
    "nr": "A15",
    "titel": "Primzahlen und das Sieb des Eratosthenes",
    "bloecke": [
        t("Eine **Primzahl** ist eine natürliche Zahl größer als 1, die genau zwei positive Teiler hat: "
          "1 und sich selbst."),
        li("Primzahlen: 2, 3, 5, 7, 11, 13, 17, 19",
           "1 ist keine Primzahl, denn sie hat nur einen positiven Teiler.",
           "4 ist keine Primzahl: Teiler 1, 2, 4.",
           "9 ist keine Primzahl: Teiler 1, 3, 9."),
        t("**Grundidee des Siebs:** Statt jede Zahl einzeln auf alle möglichen Teiler zu prüfen, streicht man "
          "systematisch die Vielfachen bereits gefundener Primzahlen. Alle Zahlen, die am Ende nicht gestrichen "
          "wurden, sind Primzahlen."),
        steps(
            "Schreibe die Zahlen 0 bis 10 auf.",
            "Streiche 0 und 1 – beide sind keine Primzahlen.",
            "2 bleibt stehen. Streiche die größeren Vielfachen: 4, 6, 8, 10.",
            "3 bleibt stehen. Streiche die größeren Vielfachen: 6, 9.",
            "4 ist bereits gestrichen und wird übersprungen.",
            "5 und 7 bleiben stehen. Bis 10 gibt es keine weiteren Vielfachen zu streichen.",
            titel="Sieb bis 10",
        ),
        t("Ergebnis: **2, 3, 5, 7**."),
        svg_block(
            """<svg viewBox="0 0 520 120" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Zahlen von 2 bis 20, Primzahlen hervorgehoben">
<g font-family="ui-monospace, monospace" font-size="13" text-anchor="middle">
<g fill="none" stroke="currentColor" stroke-opacity="0.3">
<rect x="8" y="18" width="42" height="34" rx="6"/><rect x="58" y="18" width="42" height="34" rx="6"/><rect x="108" y="18" width="42" height="34" rx="6"/><rect x="158" y="18" width="42" height="34" rx="6"/><rect x="208" y="18" width="42" height="34" rx="6"/><rect x="258" y="18" width="42" height="34" rx="6"/><rect x="308" y="18" width="42" height="34" rx="6"/><rect x="358" y="18" width="42" height="34" rx="6"/><rect x="408" y="18" width="42" height="34" rx="6"/><rect x="458" y="18" width="42" height="34" rx="6"/>
<rect x="8" y="66" width="42" height="34" rx="6"/><rect x="58" y="66" width="42" height="34" rx="6"/><rect x="108" y="66" width="42" height="34" rx="6"/><rect x="158" y="66" width="42" height="34" rx="6"/><rect x="208" y="66" width="42" height="34" rx="6"/><rect x="258" y="66" width="42" height="34" rx="6"/><rect x="308" y="66" width="42" height="34" rx="6"/><rect x="358" y="66" width="42" height="34" rx="6"/><rect x="408" y="66" width="42" height="34" rx="6"/>
</g>
<g fill="#0f766e">
<rect x="8" y="18" width="42" height="34" rx="6" opacity="0.16"/><rect x="58" y="18" width="42" height="34" rx="6" opacity="0.16"/><rect x="108" y="18" width="42" height="34" rx="6" opacity="0.16"/><rect x="158" y="18" width="42" height="34" rx="6" opacity="0.16"/><rect x="208" y="18" width="42" height="34" rx="6" opacity="0.16"/><rect x="258" y="18" width="42" height="34" rx="6" opacity="0.16"/><rect x="308" y="18" width="42" height="34" rx="6" opacity="0.16"/><rect x="358" y="18" width="42" height="34" rx="6" opacity="0.16"/>
</g>
<g fill="currentColor">
<text x="29" y="40">2</text><text x="79" y="40">3</text><text x="129" y="40">4</text><text x="179" y="40">5</text><text x="229" y="40">6</text><text x="279" y="40">7</text><text x="329" y="40">8</text><text x="379" y="40">9</text><text x="429" y="40">10</text><text x="479" y="40">11</text>
<text x="29" y="88">12</text><text x="79" y="88">13</text><text x="129" y="88">14</text><text x="179" y="88">15</text><text x="229" y="88">16</text><text x="279" y="88">17</text><text x="329" y="88">18</text><text x="379" y="88">19</text><text x="429" y="88">20</text>
</g>
</g>
<text x="8" y="118" font-family="system-ui, sans-serif" font-size="10" fill="currentColor" opacity="0.7">Grün hinterlegt: Primzahlen bis 20</text>
</svg>""",
            titel="Primzahlen bis 20",
        ),
        code("N = 10\n\nist_primzahl = []\n\nfor zahl in range(N + 1):\n    ist_primzahl.append(True)\n\nist_primzahl[0] = False\nist_primzahl[1] = False\n\nfor zahl in range(2, N + 1):\n    if ist_primzahl[zahl] == True:\n        vielfaches = zahl * 2\n\n        while vielfaches <= N:\n            ist_primzahl[vielfaches] = False\n            vielfaches = vielfaches + zahl\n\nprimzahlen = []\n\nfor zahl in range(2, N + 1):\n    if ist_primzahl[zahl] == True:\n        primzahlen.append(zahl)\n\nprint(primzahlen)",
             ausgabe="[2, 3, 5, 7]", titel="Sieb in Python"),
        tab(["Code", "Bedeutung"],
            [["`N = 10`", "Die obere Grenze wird festgelegt."],
             ["`ist_primzahl = []`", "Erstellt eine leere Liste."],
             ["`for zahl in range(N + 1):`", "Geht von 0 bis einschließlich N."],
             ["`ist_primzahl.append(True)`", "Markiert jede Zahl zunächst als möglich."],
             ["`ist_primzahl[0] = False`", "0 ist keine Primzahl."],
             ["`ist_primzahl[1] = False`", "1 ist keine Primzahl."],
             ["`if ist_primzahl[zahl] == True:`", "Prüft, ob die Zahl noch nicht gestrichen ist."],
             ["`vielfaches = zahl * 2`", "Beginnt beim Doppelten; die Zahl selbst bleibt stehen."],
             ["`while vielfaches <= N:`", "Streicht, solange das Vielfache höchstens N ist."],
             ["`ist_primzahl[vielfaches] = False`", "Markiert das Vielfache als keine Primzahl."],
             ["`vielfaches = vielfaches + zahl`", "Geht zum nächsten Vielfachen."],
             ["`primzahlen.append(zahl)`", "Übernimmt eine nicht gestrichene Zahl ins Ergebnis."]],
            titel="Zeile für Zeile"),
        merke("`range(N + 1)` ist nötig, weil der Endwert bei `range()` nicht mitgezählt wird. "
              "Beim Streichen startet man bei `zahl * 2`, damit die Primzahl selbst stehen bleibt."),
        t("Für N = 20 lautet die Ausgabe: `[2, 3, 5, 7, 11, 13, 17, 19]`."),
        tipp("Die äußere `for`-Schleife geht die möglichen Primzahlen durch. Die innere `while`-Schleife streicht "
             "für jede gefundene Primzahl deren Vielfache."),
    ],
})

# ---------------------------------------------------------------- A16
ABSCHNITTE.append({
    "id": "checkliste-python",
    "nr": "A16",
    "titel": "Das kann ich jetzt",
    "bloecke": [
        t("Hake ab, was du sicher kannst. Alles, was noch offen ist, kannst du im Aufschrieb nachlesen "
          "oder in den Aufgaben gezielt üben."),
        check(
            "Variablen und Datentypen erkennen.",
            "Eingaben mit `input()` abfragen und bei Bedarf umwandeln.",
            "Ausgaben mit `print()` verstehen und mit f-Strings formatieren.",
            "Rechen- und Vergleichszeichen unterscheiden.",
            "Bedingungen mit `if`, `elif` und `else` nachvollziehen.",
            "`for`-Schleifen und `range()` erklären.",
            "`while`-Schleifen nachvollziehen und Endlosschleifen erkennen.",
            "Listen und ihre Indizes verwenden.",
            "Funktionen mit `def` und `return` verstehen.",
            "ein vorgegebenes Programm Schritt für Schritt auswerten.",
            "fehlende Programmteile sinnvoll ergänzen.",
            "die Spiegel-Formel für Pixel anwenden.",
            "das Sieb des Eratosthenes erklären und den Python-Code nachvollziehen.",
            titel="Python – Checkliste",
        ),
        info("Tipp: Wechsle danach in den Modus **Nur Aufgaben** und filtere nach einem Thema, das noch offen ist."),
    ],
})

# ---------------------------------------------------------------- Fragen
FRAGEN = []

FRAGEN += [
    q("Was macht `print()`?", ["Es fragt eine Eingabe ab.", "Es gibt etwas auf dem Bildschirm aus.", "Es löscht eine Variable."], 1,
      "Grundlagen", "eingabe-ausgabe", tipp="Denk an die Ausgabe im Terminal.",
      weg="`print` kommt von „print“ = drucken/ausgeben.", erklaerung="`print(...)` schreibt Werte auf den Bildschirm."),
    q("Welcher Datentyp speichert ganze Zahlen?", ["str", "float", "int"], 2,
      "Grundlagen", "variablen", tipp="„integer“ bedeutet ganzzahlig.",
      erklaerung="`int` steht für ganze Zahlen ohne Nachkommastellen."),
    q("Was liefert `input()` zurück?", ["Einen Text (str)", "Immer eine ganze Zahl", "Immer einen Wahrheitswert"], 0,
      "Grundlagen", "eingabe-ausgabe", tipp="Auch eine eingetippte 5 ist zunächst Text.",
      weg="Erst `int(...)` macht aus dem Text eine Zahl.", erklaerung="`input()` liefert immer einen String."),
    q("Was bedeutet `=` in Python?", ["Zwei Werte vergleichen", "Einer Variablen einen Wert zuweisen", "Eine Schleife starten"], 1,
      "Grundlagen", "variablen", tipp="Ein Gleichheitszeichen, eine Zuweisung.",
      erklaerung="`=` speichert einen Wert in einer Variable. Der Vergleich heißt `==`."),
    q("Was bedeutet `==`?", ["Zuweisung", "Multiplikation", "Gleichheitsvergleich"], 2,
      "Grundlagen", "variablen", tipp="Zwei Zeichen – zwei Werte werden verglichen.",
      erklaerung="`==` prüft, ob zwei Werte gleich sind, und liefert `True` oder `False`."),
    q("Was ist das Ergebnis von `2 ** 3`?", ["6", "8", "9"], 1,
      "Operatoren", "rechenzeichen", tipp="`**` bedeutet Potenz, nicht Mal.",
      weg="2 · 2 · 2 = 8.", erklaerung="`2 ** 3` rechnet 2 hoch 3 und ergibt 8."),
    q("Was ist das Ergebnis von `10 % 3`?", ["1", "3", "0"], 0,
      "Operatoren", "rechenzeichen", tipp="Modulo liefert den Rest.",
      weg="10 = 3 · 3 + 1. Der Rest ist 1.", erklaerung="`10 % 3` ergibt 1."),
    q("Was ist das Ergebnis von `10 // 3`?", ["3.33", "1", "3"], 2,
      "Operatoren", "rechenzeichen", tipp="`//` schneidet die Nachkommastellen ab.",
      weg="10 geteilt durch 3 ist 3 Rest 1; die Ganzzahldivision nimmt nur die 3.", erklaerung="`10 // 3` ergibt 3."),
    q("Was bedeutet `!=`?", ["Gleich", "Ungleich", "Größer als"], 1,
      "Operatoren", "vergleiche", tipp="Das Ausrufezeichen steht für „nicht“.",
      erklaerung="`!=` prüft, ob zwei Werte ungleich sind."),
    q("Welcher Datentyp speichert `True` oder `False`?", ["bool", "str", "float"], 0,
      "Grundlagen", "variablen", tipp="Der Name kommt von „boolean“.",
      erklaerung="`bool` kennt nur die beiden Wahrheitswerte `True` und `False`."),
    q("Was macht eine `for`-Schleife?", ["Sie wiederholt Anweisungen für mehrere Werte.", "Sie löscht eine Liste.", "Sie beendet das Programm."], 0,
      "Schleifen", "schleifen", tipp="„for“ steht für „für jeden Wert“.",
      erklaerung="Eine `for`-Schleife geht eine Wertefolge durch und wiederholt den Block für jeden Wert."),
    q("Welche Zahlen erzeugt `range(4)`?", ["1, 2, 3, 4", "0, 1, 2, 3", "0, 1, 2, 3, 4"], 1,
      "Schleifen", "schleifen", tipp="Start bei 0, Endwert nicht mitzählen.",
      weg="Beginne bei 0 und stoppe vor 4.", erklaerung="`range(4)` liefert 0, 1, 2 und 3."),
    q("Welche Zahlen erzeugt `range(2, 6)`?", ["2, 3, 4, 5", "2, 3, 4, 5, 6", "1, 2, 3, 4, 5"], 0,
      "Schleifen", "schleifen", tipp="Start bei 2, Ende vor 6.",
      erklaerung="`range(2, 6)` liefert 2, 3, 4 und 5."),
    q("Was macht `range(2, 10, 2)`?", ["2, 4, 6, 8", "2, 3, 4, 5, 6, 7, 8, 9", "2, 4, 6, 8, 10"], 0,
      "Schleifen", "schleifen", tipp="Die dritte Zahl ist die Schrittweite.",
      weg="Starte bei 2 und addiere jeweils 2, solange die Zahl kleiner als 10 ist.", erklaerung="`range(2, 10, 2)` erzeugt 2, 4, 6 und 8."),
    q("Was bedeutet `while`?", ["Wiederhole den Code genau einmal.", "Wiederhole den Code, solange eine Bedingung wahr ist.", "Beende die Schleife."], 1,
      "Schleifen", "schleifen", tipp="„while“ heißt „solange“.",
      erklaerung="Eine `while`-Schleife läuft, solange ihre Bedingung wahr ist."),
    q("Was macht `break`?", ["Es beendet die Schleife sofort.", "Es überspringt nur einen Durchlauf.", "Es startet eine neue Schleife."], 0,
      "Schleifen", "schleifen", tipp="„break“ heißt „abbrechen“.",
      erklaerung="`break` verlässt die aktuelle Schleife sofort."),
    q("Was macht `continue`?", ["Es beendet das gesamte Programm.", "Es überspringt den Rest des aktuellen Durchlaufs.", "Es löscht die Schleifenvariable."], 1,
      "Schleifen", "schleifen", tipp="Danach kommt der nächste Durchlauf.",
      erklaerung="`continue` springt zum nächsten Schleifendurchlauf."),
    q("Wann wird `else` ausgeführt?", ["Immer zuerst.", "Wenn keine vorherige Bedingung zutrifft.", "Nur wenn alle Bedingungen wahr sind."], 1,
      "Bedingungen", "bedingungen", tipp="`else` ist der „sonst“-Fall.",
      erklaerung="`else` greift, wenn keine der vorherigen Bedingungen wahr war."),
    q("Was bedeutet `and`?", ["Mindestens eine Bedingung muss wahr sein.", "Beide Bedingungen müssen wahr sein.", "Alle Bedingungen werden umgedreht."], 1,
      "Bedingungen", "vergleiche", tipp="UND verlangt beides.",
      erklaerung="`and` ist nur wahr, wenn beide Teilbedingungen wahr sind."),
    q("Was ist eine Endlosschleife?", ["Eine Schleife, die nie ausgeführt wird.", "Eine Schleife, die immer weiterläuft.", "Eine Schleife mit genau zwei Durchläufen."], 1,
      "Schleifen", "schleifen", tipp="Die Bedingung bleibt dauerhaft wahr.",
      erklaerung="Bei einer Endlosschleife wird die Abbruchbedingung nie falsch – meist wird eine Variable nicht verändert."),
    q("Welchen Index hat das erste Element einer Liste?", ["0", "1", "-1"], 0,
      "Listen", "listen", tipp="Python zählt ab 0.",
      erklaerung="Das erste Element steht bei Index 0."),
    q("Was macht `append()`?", ["Es entfernt das letzte Element.", "Es fügt ein Element am Ende hinzu.", "Es zählt die Elemente."], 1,
      "Listen", "listen", tipp="„append“ heißt „anhängen“.",
      erklaerung="`liste.append(wert)` hängt einen Wert hinten an."),
    q("Was macht `len()`?", ["Es zählt die Elemente einer Liste.", "Es sortiert eine Liste.", "Es addiert alle Werte."], 0,
      "Listen", "listen", tipp="„length“ = Länge.",
      erklaerung="`len(liste)` liefert die Anzahl der Elemente."),
    q("Was macht `remove(7)`?", ["Es entfernt den Wert 7.", "Es fügt 7 hinzu.", "Es gibt den Index 7 aus."], 0,
      "Listen", "listen", tipp="`remove` entfernt nach Wert, nicht nach Position.",
      erklaerung="`liste.remove(7)` entfernt das erste Element mit dem Wert 7."),
    q("Was macht `pop()` ohne Argument?", ["Es entfernt das erste Element.", "Es entfernt das letzte Element.", "Es löscht die gesamte Liste."], 1,
      "Listen", "listen", tipp="„pop“ nimmt hinten weg.",
      erklaerung="`liste.pop()` entfernt das letzte Element und gibt es zurück."),
    q("Was macht `def`?", ["Es definiert eine Funktion.", "Es gibt einen Text aus.", "Es erstellt eine Liste."], 0,
      "Funktionen", "funktionen", tipp="„def“ beginnt eine Definition.",
      erklaerung="Mit `def name(...):` beginnt eine Funktionsdefinition."),
    q("Was macht `return`?", ["Es beendet immer das ganze Programm.", "Es gibt einen Wert aus einer Funktion zurück.", "Es fragt einen Wert ab."], 1,
      "Funktionen", "funktionen", tipp="Der Wert geht an die aufrufende Stelle zurück.",
      erklaerung="`return` beendet die Funktion und gibt einen Wert zurück."),
    q("Was ist der Unterschied zwischen `print()` und `return`?", ["Beide machen immer genau dasselbe.", "`print()` zeigt etwas an, `return` gibt einen Wert zurück.", "`return` zeigt immer einen Text an."], 1,
      "Funktionen", "funktionen", tipp="Anzeigen ist nicht dasselbe wie zurückgeben.",
      erklaerung="`print()` erzeugt eine sichtbare Ausgabe. `return` liefert einen Wert zum Weiterrechnen."),
    q("Was gibt `sum([2, 3, 5])` zurück?", ["10", "8", "5"], 0,
      "Listen", "listen", tipp="Addiere alle drei Zahlen.",
      weg="2 + 3 + 5 = 10.", erklaerung="`sum` addiert die Werte der Liste."),
    q("Was bedeutet `\\n`?", ["Tabulator", "Zeilenumbruch", "Backslash"], 1,
      "Ein-/Ausgabe", "formatierung", tipp="„n“ steht für new line.",
      erklaerung="`\\n` erzeugt einen Zeilenumbruch."),
]

# ---------------------------------------------------------------- A20 einfach
FRAGEN += [
    qk("Was speichert die Variable `x` nach `x = 4` und `x = x + 3`?", ["7"], "Grundlagen", "variablen",
       tipp="Rechne zuerst die rechte Seite aus.", weg="`4 + 3 = 7`; dieser Wert wird wieder in `x` gespeichert.",
       erklaerung="`x` hat am Ende den Wert 7."),
    ql("12 ist {{1}}, 3.5 ist {{2}}, \"Hallo\" ist {{3}} und False ist {{4}}.",
       [["int"], ["float"], ["str"], ["bool"]], "Grundlagen", "variablen",
       tipp="Ganze Zahl, Kommazahl, Text, Wahrheitswert.",
       weg="12 hat keine Nachkommastellen, 3.5 schon. Text steht in Anführungszeichen, True/False sind Wahrheitswerte.",
       erklaerung="int, float, str und bool sind die vier Grundtypen."),
    q("Was ist der Unterschied zwischen `=` und `==`?",
      ["`=` vergleicht, `==` speichert.", "`=` speichert einen Wert, `==` vergleicht zwei Werte.", "Es gibt keinen Unterschied."], 1,
      "Grundlagen", "variablen", tipp="Ein Zeichen speichert, zwei Zeichen vergleichen.",
      erklaerung="`=` ist die Zuweisung, `==` der Gleichheitsvergleich."),
    qk("Welche Ausgabe erzeugt `print(3 + 4)`?", ["7"], "Operatoren", "rechenzeichen",
       tipp="Ohne Anführungszeichen wird gerechnet.", weg="3 + 4 = 7.", erklaerung="`print` gibt das Ergebnis 7 aus."),
    q("Was liefert `range(4)`?", ["0, 1, 2, 3", "1, 2, 3, 4", "0, 1, 2, 3, 4"], 0,
      "Schleifen", "schleifen", tipp="Start bei 0, Endwert nicht mitzählen.",
      erklaerung="`range(4)` liefert die vier Zahlen 0 bis 3."),
    qk("Welchen Index hat das erste Element einer Liste?", ["0"], "Listen", "listen",
       tipp="Python beginnt bei 0.", erklaerung="Das erste Element steht bei Index 0."),
    q("Was macht `append()`?", ["Fügt ein Element am Ende der Liste hinzu.", "Entfernt das erste Element.", "Sortiert die Liste."], 0,
      "Listen", "listen", tipp="„append“ = anhängen.",
      erklaerung="`append` erweitert die Liste hinten um einen Wert."),
    qk("Was ergibt `17 % 5`?", ["2"], "Operatoren", "rechenzeichen",
       tipp="Suche den Rest.", weg="17 = 3 · 5 + 2. Der Rest ist 2.", erklaerung="`17 % 5` ergibt 2."),
]

# ---------------------------------------------------------------- A20 mittel
FRAGEN += [
    qk("Bestimme die Ausgabe:\n`summe = 0`\n`for x in range(1, 5):`\n`    summe = summe + x`\n`print(summe)`",
       ["10"], "Schleifen", "schleifen", schwierigkeit=2,
       tipp="Addiere 1, 2, 3 und 4.", weg="0 + 1 + 2 + 3 + 4 = 10.",
       erklaerung="Die Schleife läuft für 1, 2, 3 und 4; die Summe ist 10."),
    ql("if zahl > 0:\n    print(\"positiv\")\n{{1}} zahl < 0:\n    print(\"negativ\")\n{{2}}:\n    print(\"null\")",
       [["elif"], ["else"]], "Bedingungen", "bedingungen", schwierigkeit=2,
       tipp="Erst die zweite Bedingung, dann der Restfall.",
       weg="Nach `if` kommt `elif` für die nächste Prüfung und `else` für alle übrigen Fälle.",
       erklaerung="`elif zahl < 0:` prüft negativ, `else:` fängt die Null ab.",
       frage="Ergänze den Code.", mono=True),
    qk("Gegeben ist `liste = [3, 6, 9]`. Welche Zeile hängt 12 an?",
       ["liste.append(12)", "liste.append[12]", "liste.add(12)"], "Listen", "listen", schwierigkeit=2,
       tipp="Klammern gehören zum Funktionsaufruf.", weg="`append` wird mit runden Klammern aufgerufen.",
       erklaerung="`liste.append(12)` hängt die 12 hinten an."),
    q("Warum endet diese Schleife?\n`x = 1`\n`while x < 4:`\n`    print(x)`\n`    x = x + 1`",
      ["Weil x in jedem Durchlauf größer wird und irgendwann nicht mehr kleiner als 4 ist.",
       "Weil print die Schleife beendet.",
       "Sie endet nicht."], 0,
      "Schleifen", "schleifen", schwierigkeit=2,
      tipp="Achte auf `x = x + 1`.", weg="x nimmt die Werte 1, 2, 3 an. Bei 4 ist `x < 4` falsch.",
      erklaerung="Die Erhöhung verändert die Bedingung, deshalb endet die Schleife nach drei Durchläufen."),
    q("Welche Formel berechnet den Durchschnitt von drei eingelesenen Zahlen?",
      ["`summe / 3`", "`summe * 3`", "`summe - 3`"], 0,
      "Programme lesen", "programme-lesen", schwierigkeit=2,
      tipp="Durchschnitt = Summe geteilt durch Anzahl.",
      erklaerung="Bei drei Werten teilt man die Summe durch 3."),
]

# ---------------------------------------------------------------- A20 schwer
FRAGEN += [
    qk("Welche Ausgabe hat das Programm?\n`zahlen = [2, 4, 6]`\n`summe = 0`\n`for zahl in zahlen:`\n`    if zahl > 2:`\n`        summe = summe + zahl`\n`print(summe)`",
       ["10"], "Programme lesen", "programme-lesen", schwierigkeit=3,
       tipp="Nur Werte größer als 2 werden addiert.", weg="4 und 6 werden addiert: 4 + 6 = 10. Die 2 wird übersprungen.",
       erklaerung="Die Bedingung `zahl > 2` lässt nur 4 und 6 durch; die Summe ist 10."),
    ql("zahlen = [2, 4, 6]\nzahlen.{{1}}(8)\nprint(zahlen[{{2}}])",
       [["append"], ["3"]], "Fehler & Lücken", "fehler", schwierigkeit=3,
       tipp="Die Liste soll wachsen; danach wird das neue Element gelesen.",
       weg="`append(8)` hängt die 8 an. Sie steht dann bei Index 3.",
       erklaerung="Nach dem Anhängen ist die Liste `[2, 4, 6, 8]`; Index 3 liefert die 8.",
       frage="Ergänze den Code.", mono=True),
    q("Welche Funktion addiert zwei Zahlen und gibt das Ergebnis zurück?",
      ["`def addiere(a, b):`\n`    print(a + b)`",
       "`def addiere(a, b):`\n`    return a + b`",
       "`def addiere(a, b):`\n`    a + b`"], 1,
      "Funktionen", "funktionen", schwierigkeit=3,
      tipp="Zurückgeben heißt `return`.", weg="Nur `return` liefert den Wert an die aufrufende Stelle.",
      erklaerung="`return a + b` gibt die Summe zurück; `print` würde sie nur anzeigen."),
    qr("Bringe die Schritte des Siebs des Eratosthenes in die richtige Reihenfolge.",
       ["Zahlen von 0 bis N notieren.",
        "0 und 1 als keine Primzahlen markieren.",
        "Bei 2 beginnen und die größeren Vielfachen streichen.",
        "Zur nächsten nicht gestrichenen Zahl gehen und deren Vielfache streichen.",
        "Alle nicht gestrichenen Zahlen ab 2 als Primzahlen ausgeben."],
       "Sieb", "sieb", schwierigkeit=3,
       tipp="Erst vorbereiten, dann systematisch streichen, am Ende einsammeln.",
       weg="Das Sieb arbeitet von kleinen zu großen Zahlen und streicht jeweils Vielfache.",
       erklaerung="Die Reihenfolge ist: notieren, 0/1 streichen, Vielfache markieren, wiederholen, Ergebnis ausgeben."),
    qk("Welche Primzahlen liefert das Sieb für N = 20?", ["[2, 3, 5, 7, 11, 13, 17, 19]", "2, 3, 5, 7, 11, 13, 17, 19"],
       "Sieb", "sieb", schwierigkeit=3,
       tipp="Prüfe jede Zahl bis 20.", weg="Gestrichen werden Vielfache von 2, 3 und 5; übrig bleiben die acht Primzahlen.",
       erklaerung="Bis 20 sind 2, 3, 5, 7, 11, 13, 17 und 19 prim."),
    qk("Berechne die neue x-Koordinate für x = 20 bei einer Bildbreite von 80.",
       ["59", "x_neu = 59"], "Pixel", "pixel", schwierigkeit=3,
       tipp="`x_neu = Breite - 1 - x`.", weg="80 - 1 - 20 = 59.",
       erklaerung="Die gespiegelte Position ist 59."),
]

# ---------------------------------------------------------------- Vokabeln
VOKABELN = [
    kapitel("p11", "1.1 Variablen und Datentypen", "Werte speichern und ihre Typen erkennen.",
        karte("Variable", "Ein benannter Speicherplatz für einen Wert.", "alter = 16"),
        karte("int", "Ganze Zahl ohne Nachkommastellen.", "16", "Beispiel: 0, 7, -3"),
        karte("float", "Kommazahl mit Nachkommastellen.", "18.5", "In Python mit Punkt, nicht mit Komma."),
        karte("str", "Text oder Zeichenkette.", '"Lea"', "Text steht in Anführungszeichen."),
        karte("bool", "Wahrheitswert mit genau zwei Möglichkeiten.", "True / False"),
        karte("type()", "Gibt den Datentyp eines Wertes zurück.", "type(5) → int"),
        karte("=", "Weist einer Variablen einen Wert zu.", "zahl = 5"),
        karte("==", "Vergleicht zwei Werte auf Gleichheit.", "zahl == 5", "Ergebnis ist True oder False."),
        karte("Anweisung", "Ein einzelner Befehl in einem Programm.", "print(\"Hallo\")"),
    ),
    kapitel("p12", "1.2 Eingaben und Ausgaben", "Mit dem Programm sprechen.",
        karte("input()", "Fragt eine Eingabe ab. Das Ergebnis ist immer Text.", 'name = input("Name? ")'),
        karte("int()", "Wandelt einen passenden Wert in eine ganze Zahl um.", 'int("12") → 12'),
        karte("float()", "Wandelt einen passenden Wert in eine Kommazahl um.", 'float("2.5") → 2.5'),
        karte("str()", "Wandelt einen Wert in Text um.", 'str(12) → "12"'),
        karte("print()", "Gibt etwas auf dem Bildschirm aus.", 'print("Hallo")'),
        karte("f-String", "Text, in den Variablen mit geschweiften Klammern eingesetzt werden.", 'f"{name} ist {alter} Jahre alt."', "Das f steht direkt vor dem Anführungszeichen."),
    ),
    kapitel("p13", "1.3 Rechenoperatoren", "Rechnen und Reste bestimmen.",
        karte("+", "Addition.", "4 + 3 → 7"),
        karte("-", "Subtraktion.", "8 - 3 → 5"),
        karte("*", "Multiplikation.", "4 * 3 → 12"),
        karte("/", "Division mit Nachkommastellen.", "7 / 2 → 3.5"),
        karte("//", "Ganzzahldivision; Nachkommastellen werden weggelassen.", "7 // 2 → 3"),
        karte("%", "Modulo: Rest einer Division.", "7 % 2 → 1", "10 % 3 = 1, denn 10 = 3 · 3 + 1."),
        karte("**", "Potenzieren.", "2 ** 3 → 8"),
    ),
    kapitel("p14", "1.4 Vergleiche und Logik", "Bedingungen formulieren.",
        karte("==", "gleich", "5 == 5 → True"),
        karte("!=", "ungleich", "5 != 3 → True"),
        karte("<", "kleiner als", "3 < 5 → True"),
        karte(">", "größer als", "3 > 5 → False"),
        karte("<=", "kleiner oder gleich", "5 <= 5 → True"),
        karte(">=", "größer oder gleich", "5 >= 6 → False"),
        karte("and", "UND: Beide Bedingungen müssen wahr sein.", "alter >= 16 and alter < 18"),
        karte("or", "ODER: Mindestens eine Bedingung muss wahr sein.", "note == 1 or note == 2"),
        karte("not", "NICHT: Kehrt den Wahrheitswert um.", "not bestanden"),
    ),
    kapitel("p15", "1.5 Bedingungen", "Entscheidungen im Programm.",
        karte("if", "Führt den Block aus, wenn die Bedingung wahr ist.", "if punkte >= 50:"),
        karte("elif", "Prüft eine weitere Bedingung, wenn die vorherige falsch war.", "elif punkte >= 25:"),
        karte("else", "Führt den Restfall aus, wenn keine Bedingung zutraf.", "else:"),
        karte("Doppelpunkt", "Kündigt nach if, elif, else, for, while und def einen Block an.", "if zahl > 0:"),
        karte("Einrückung", "Zeigt, welche Zeilen zu einem Block gehören.", "üblich: vier Leerzeichen"),
    ),
    kapitel("p16", "1.6 Schleifen", "Anweisungen wiederholen.",
        karte("for", "Geht eine vorgegebene Folge von Werten durch.", "for zahl in range(5):"),
        karte("while", "Wiederholt etwas, solange die Bedingung wahr ist.", "while zahl < 5:"),
        karte("range()", "Erzeugt eine Zahlenfolge für Schleifen.", "range(2, 10, 2) → 2, 4, 6, 8", "Der Endwert wird nicht mitgezählt."),
        karte("break", "Beendet die Schleife sofort.", "if zahl == 3: break"),
        karte("continue", "Überspringt den Rest des aktuellen Durchlaufs.", "if zahl == 2: continue"),
        karte("Endlosschleife", "Eine Schleife, deren Bedingung nie falsch wird.", "while True:", "Meist wird eine Variable im Block nicht verändert."),
        karte("verschachtelte Schleife", "Eine Schleife innerhalb einer anderen Schleife.", "äußere for-Schleife + innere while-Schleife", "Die innere läuft pro äußerem Durchlauf vollständig."),
    ),
    kapitel("p17", "1.7 Listen", "Mehrere Werte geordnet speichern.",
        karte("Liste", "Speichert mehrere Werte in einer Reihenfolge.", "zahlen = [4, 7, 2, 9]"),
        karte("Index", "Position eines Elements in einer Liste; beginnt bei 0.", "zahlen[0] ist das erste Element."),
        karte("append()", "Fügt ein Element am Ende der Liste hinzu.", "zahlen.append(5)"),
        karte("remove()", "Entfernt das erste Element mit diesem Wert.", "zahlen.remove(7)"),
        karte("pop()", "Entfernt das letzte Element und gibt es zurück.", "zahlen.pop()"),
        karte("len()", "Gibt die Anzahl der Elemente zurück.", "len([4, 7, 2]) → 3"),
        karte("sum()", "Addiert alle Zahlen einer Liste.", "sum([2, 3, 5]) → 10"),
        karte("for x in liste", "Geht alle Elemente einer Liste nacheinander durch.", "for zahl in zahlen: print(zahl)"),
    ),
    kapitel("p18", "1.8 Funktionen", "Code als Baustein wiederverwenden.",
        karte("def", "Beginnt eine Funktionsdefinition.", "def addiere(a, b):"),
        karte("Parameter", "Werte, die eine Funktion beim Aufruf entgegennimmt.", "a und b in addiere(a, b)"),
        karte("return", "Gibt einen Wert aus der Funktion zurück.", "return a + b"),
        karte("Funktionsaufruf", "Führt eine Funktion mit konkreten Werten aus.", "addiere(3, 4)"),
    ),
    kapitel("p19", "1.9 Ausgabe und Formatierung", "Ausgaben lesbar gestalten.",
        karte("sep", "Legt das Trennzeichen zwischen Ausgabewerten fest.", 'print("2026", "12", sep="-")'),
        karte("end", "Legt fest, was am Ende einer Ausgabe steht.", 'print("Hallo", end=" ")'),
        karte("\\n", "Zeilenumbruch.", 'print("Hallo\\nWelt")'),
        karte("\\t", "Tabulator / größerer Abstand.", 'print("Name\\tAlter")'),
        karte(":.2f", "Zeigt genau zwei Nachkommastellen.", 'f"{preis:.2f}"'),
        karte(":<10", "Mindestens 10 Zeichen breit, linksbündig.", 'f"{\'Name\':<10}"'),
    ),
    kapitel("p20", "1.10 Weitere Befehle", "Kleine Helfer für Zahlen.",
        karte("min()", "Gibt den kleinsten Wert zurück.", "min([3, 1, 5]) → 1"),
        karte("max()", "Gibt den größten Wert zurück.", "max([3, 1, 5]) → 5"),
        karte("round()", "Rundet eine Zahl.", "round(3.141, 2) → 3.14"),
    ),
    kapitel("p21", "1.11 Pixel und Bilder", "Koordinaten und Spiegeln.",
        karte("Pixel", "Ein einzelner Bildpunkt in einem Rasterbild.", "Farbe eines Pixels"),
        karte("(x, y)", "Koordinaten eines Pixels; links oben ist (0, 0).", "x waagerecht, y senkrecht"),
        karte("Breite", "Anzahl der Pixel in waagerechter Richtung.", "Bei Breite 100 gibt es x = 0 bis 99."),
        karte("Höhe", "Anzahl der Pixel in senkrechter Richtung.", "Bei Höhe 50 gibt es y = 0 bis 49."),
        karte("x_neu = Breite - 1 - x", "Formel für das horizontale Spiegeln.", "Breite 100, x = 20 → x_neu = 79", "y bleibt unverändert."),
    ),
    kapitel("p22", "2.1 Programme und Muster", "Typische Aufgabenmuster.",
        karte("Durchschnitt", "Summe aller Werte geteilt durch ihre Anzahl.", "sum(werte) / len(werte)"),
        karte("Sieb des Eratosthenes", "Verfahren, das Vielfache von Primzahlen streicht, um alle Primzahlen bis N zu finden.", "2, 4, 6, 8, … streichen, dann 3, 6, 9, …", "Am Ende bleiben die Primzahlen übrig."),
        karte("range(N + 1)", "Durchläuft 0 bis einschließlich N.", "for zahl in range(N + 1):", "Nötig, weil der Endwert bei range nicht mitzählt."),
        karte("zahl * 2", "Startwert beim Streichen im Sieb.", "vielfaches = zahl * 2", "Die Primzahl selbst bleibt stehen."),
    ),
]

FORMELN = [
    {"titel": "Durchschnitt", "formel": "Durchschnitt = Summe / Anzahl", "erklaerung": "In Python: `sum(werte) / len(werte)`. Eine leere Liste darf nicht durch 0 geteilt werden."},
    {"titel": "Horizontal spiegeln", "formel": "x_neu = Breite - 1 - x", "erklaerung": "Die y-Position bleibt gleich. Die 1 wird abgezogen, weil die Zählung bei 0 beginnt."},
    {"titel": "Division mit Rest", "formel": "a = (a // b) * b + (a % b)", "erklaerung": "Ganzzahldivision und Modulo gehören zusammen: Ergebnis mal Divisor plus Rest ergibt wieder a."},
    {"titel": "Teilbarkeit", "formel": "zahl % teiler == 0", "erklaerung": "Ist der Rest 0, ist die Zahl ohne Rest teilbar."},
]

QUELLEN = [
    {"titel": "Eigener Aufschrieb: Python-Grundlagen, Befehle und Übungsaufgaben"},
]

CONTENT = {
    "id": "python",
    "titel": "Python",
    "untertitel": "Programmieren verstehen – von Variablen bis zum Sieb des Eratosthenes",
    "fach": "Informatik",
    "icon": "🐍",
    "farbe": "#2563eb",
    "prioritaet": 2,
    "abschnitte": ABSCHNITTE,
    "fragen": FRAGEN,
    "vokabeln": VOKABELN,
    "formeln": FORMELN,
    "quellen": QUELLEN,
}
