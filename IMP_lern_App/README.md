# Lernwerk – Python & RSA

Statische Lernwebsite für den IMP-Unterricht. Drei Arten zu lernen, für jedes Thema:

1. **Lesen** – Erklärungen in Abschnitten, mit Beispielen, Tabellen, Code und Bildern.
2. **Üben** – nur Aufgaben, mit Tipp, Lösungsweg und Lösung zu jeder einzelnen Frage.
3. **Vokabeln** – Karteikarten mit Umdrehen, Selbsteinschätzung und Wiederholung.

Dazu gibt es **Nachschlagen** mit allen Begriffen, Formeln und Befehlen zum Suchen.

Alles läuft ohne Server-Logik, ohne Framework und ohne externe Schriften oder CDNs. Der Fortschritt wird lokal im Browser gespeichert (`localStorage`). Es gibt kein Konto und keine Datenübertragung.

---

## Lokal starten

**Am einfachsten:** `Start.command` doppelklicken. Das startet einen kleinen Python-Server und öffnet die Website im Browser.

**Im Terminal:**

```bash
python3 serve.py
```

Weitere Optionen:

```bash
python3 serve.py --no-open      # Browser nicht automatisch öffnen
python3 serve.py --port 8080    # anderer Port
```

`serve.py` baut bei jedem Abruf von `content/index.json` die Inhaltsliste neu. Eine neue JSON-Datei in `content/` wird deshalb nach einem Neuladen der Seite sofort erkannt.

> **Wichtig:** `index.html` nicht direkt per Doppelklick öffnen. Der Browser blockiert dann das Laden der JSON-Dateien (`file://`). Immer über `serve.py` bzw. GitHub Pages gehen.

Voraussetzung: Python 3.9 oder neuer. Sonst wird nichts installiert.

---

## Auf GitHub Pages veröffentlichen

1. Ordner in ein GitHub-Repository legen und auf den Branch `main` pushen.
2. Im Repository unter **Settings → Pages** als Quelle **GitHub Actions** wählen.
3. Der Workflow `.github/workflows/pages.yml` läuft bei jedem Push auf `main`:
   - erzeugt `content/index.json` mit `python3 tools/build_index.py`,
   - lädt die Website als Pages-Artefakt hoch,
   - veröffentlicht sie.

Die Adresse ist danach `https://<benutzername>.github.io/<repo>/`. Alle Pfade sind relativ, deshalb funktioniert das auch im Unterordner eines Projekt-Repositories.

Wird nur eine Inhaltsdatei geändert, reicht ein Push – der Index wird automatisch neu gebaut. Die Datei `content/index.json` muss nicht von Hand gepflegt werden.

---

## Einen neuen Lernbereich hinzufügen

1. `authoring/vorlage.json` kopieren nach `content/mein-thema.json`.
2. In der Kopie `id`, `titel`, `untertitel`, `fach`, `icon` und `farbe` anpassen.
3. Abschnitte, Fragen, Vokabelkarten und Formeln eintragen.
4. Lokal die Seite neu laden (der Server baut den Index neu) oder die Datei committen und pushen.

Die `id` muss eindeutig sein und darf keine Leerzeichen enthalten (z. B. `mathe-vektoren`). Der Dateiname ist frei; er sollte aber eindeutig sein.

### Aufbau der Inhaltsdatei

```jsonc
{
  "id": "mein-thema",
  "titel": "Mein Thema",
  "untertitel": "Kurze Beschreibung",
  "fach": "Fach",
  "icon": "📘",
  "farbe": "#2563eb",
  "prioritaet": 0,

  "abschnitte": [ /* Erklärungen */ ],
  "fragen": [ /* Aufgaben */ ],
  "vokabeln": [ /* Karteikarten */ ],
  "formeln": [ /* Nachschlagen */ ],
  "quellen": [ /* Nachschlagen */ ]
}
```

- `prioritaet` bestimmt die Reihenfolge auf der Startseite (höher = weiter vorn). Ohne Angabe: 0.
- `icon` ist ein Emoji, `farbe` eine CSS-Farbe (Hex). Die Farbe wird als Akzent für den Lernbereich verwendet.
- Alle Teile außer `id` sind optional, aber sinnvoll gefüllt.

### Abschnitte und Blöcke

```jsonc
"abschnitte": [
  {
    "id": "einstieg",
    "nr": "1",
    "titel": "Einstieg",
    "bloecke": [ /* siehe unten */ ]
  }
]
```

Die Abschnitts-`id` wird für die Adresse (`#/i/mein-thema/lesen/einstieg`) und für die Zuordnung der Fragen gebraucht. Sie muss innerhalb der Datei eindeutig sein.

Verfügbare Blocktypen:

| `typ` | Felder | Zweck |
| --- | --- | --- |
| `text` | `inhalt` | Absatz |
| `ueberschrift` | `text` | Zwischenüberschrift |
| `liste` | `punkte` (Array), optional `geordnet` | Aufzählung oder nummerierte Liste |
| `tabelle` | `kopf`, `zeilen` (Array von Arrays), optional `titel`, `mono` | Tabelle; `mono` ist ein Spaltenindex oder ein Array von Spaltenindizes für Code-Darstellung |
| `code` | `code`, optional `titel`, `ausgabe` | Codeblock mit Kopieren-Button und optionaler Ausgabe |
| `hinweis` | `art` (`merke`, `achtung`, `tipp`, `info`, `fehler`), `inhalt` oder `punkte`, optional `titel` | Farbiger Hinweiskasten |
| `schritte` | `schritte` (Array aus Strings oder `{ "t": "...", "d": "..." }`), optional `titel` | Nummerierte Schrittfolge |
| `formel` | `formel`, optional `hinweis` | Hervorgehobene Formel |
| `svg` | `svg`, optional `titel`, `text` | Eingebettetes SVG-Bild |
| `checkliste` | `punkte`, optional `titel` | Abhakbare Checkliste mit gespeichertem Fortschritt |
| `bild` | `src`, `alt`, optional `text` | Bild mit Bildunterschrift |

In Textfeldern funktionieren einfache Auszeichnungen: `` `Code` ``, `**fett**` und Zeilenumbrüche (`\n`). Mehr wird bewusst nicht interpretiert.

### Fragen

Jede Frage hat:

```jsonc
{
  "typ": "single",
  "frage": "Was macht print()?",
  "thema": "Grundlagen",
  "abschnitt": "eingabe-ausgabe",
  "schwierigkeit": 1,
  "tipp": "…",
  "weg": "…",
  "erklaerung": "…"
}
```

- `schwierigkeit`: `1` = einfach, `2` = mittel, `3` = schwer.
- `thema` erscheint als Etikett und im Themenfilter.
- `abschnitt` ordnet die Frage einem Abschnitt zu. Wird im Lernmodus unter dem Abschnitt angezeigt.
- `tipp`, `weg` und `erklaerung` sind der empfohlene Dreiklang: Hinweis → Lösungsweg → Lösung. Mindestens `erklaerung` sollte gefüllt sein.
- `code`, `codeTitel`, `codeAusgabe` sind optional und zeigen vor der Frage einen Codeblock.

Fünf Aufgabentypen:

| `typ` | Zusätzliche Felder | Bedeutung |
| --- | --- | --- |
| `single` | `optionen`, `richtig` (Array mit einem Index) | Eine richtige Antwort |
| `multi` | `optionen`, `richtig` (Array mit mehreren Indizes) | Mehrere richtige Antworten |
| `kurz` | `loesungen` (Array akzeptierter Strings) | Kurzantwort; Groß-/Kleinschreibung und Leerzeichen werden toleriert |
| `luecke` | `text` mit `{{1}}`, `{{2}}` …, `luecken` (Array von Arrays akzeptierter Antworten), optional `mono` | Lückentext |
| `reihenfolge` | `schritte` (Array von Strings) | Schritte mit Pfeiltasten sortieren |

Beispiel Lückentext:

```jsonc
{
  "typ": "luecke",
  "text": "12 ist {{1}}, 3.5 ist {{2}}.",
  "luecken": [["int"], ["float"]],
  "frage": "Ergänze die Datentypen."
}
```

### Vokabelkarten

```jsonc
"vokabeln": [
  {
    "id": "k1",
    "kapitel": "1.1 Grundbegriffe",
    "beschreibung": "Die wichtigsten Begriffe.",
    "karten": [
      {
        "vorne": "Variable",
        "hinten": "Ein benannter Speicherplatz für einen Wert.",
        "beispiel": "alter = 16",
        "hinweis": "Optionaler Zusatzhinweis."
      }
    ]
  }
]
```

Kapitel erscheinen als auswählbare Felder. Im Modus **Vokabeln** gibt es Karteikarten (umdrehen, „Gewusst“ / „Nochmal“) und eine automatisch erzeugte Multiple-Choice-Abfrage. Karten, die mehrfach richtig bewertet wurden, gelten als gefestigt und kommen seltener wieder.

### Formeln und Quellen

```jsonc
"formeln": [
  { "titel": "Satz von Euler", "formel": "a^φ(n) ≡ 1 (mod n)", "erklaerung": "…" }
],
"quellen": [
  { "titel": "Eigener Aufschrieb" }
]
```

`formeln` und `quellen` erscheinen im Modus **Nachschlagen**. Fehlen sie, wird der Bereich trotzdem angezeigt.

---

## Bausteine erweitern

Die Oberfläche ist als Baukasten aufgebaut. Neue Inhalte brauchen keinen neuen Code – neue **Darstellungsformen** oder **Aufgabentypen** schon.

### Neuen Blocktyp hinzufügen

1. Datei `app/blocks/mein-block.js` anlegen. Sie exportiert eine Funktion, die einen Block beschreibt und ein DOM-Element zurückgibt:

   ```js
   import { h, rich } from "../util.js";

   export default function meinBlock(block) {
     return h("div", { class: "blk blk-mein-block", html: rich(block.inhalt || "") });
   }
   ```

2. In `app/blocks/index.js` importieren und in `registry` eintragen:

   ```js
   import meinBlock from "./mein-block.js";
   const registry = { /* … */, "mein-block": meinBlock };
   ```

3. Optional in `app/styles.css` gestalten. Danach kann jeder Inhalt `"typ": "mein-block"` verwenden.

Unbekannte Blocktypen führen nicht zu einem Absturz: Sie werden als Hinweis „Unbekannter Block-Typ“ gerendert. So bleiben ältere Inhalte lesbar, auch wenn ein Baustein fehlt.

### Neuen Aufgabentyp hinzufügen

1. Datei `app/questions/mein-typ.js` anlegen. Sie exportiert ein Objekt mit `id` und `build(question)`. `build` liefert:

   ```js
   {
     node,              // DOM-Element mit der Eingabe
     ready(),           // true, wenn etwas eingegeben wurde
     check(),           // { ok: true|false, detail?: "…" }
     reveal(),          // Lösung einblenden
     reset()            // Eingabe zurücksetzen
   }
   ```

2. In `app/questions/index.js` importieren und registrieren.

Die gemeinsame Karte (`app/questions/card.js`) kümmert sich automatisch um Tipp, Lösungsweg, Prüfen, Lösung, Nochmal und das Speichern des Ergebnisses. Der neue Typ muss sich also nur um seine eigene Eingabe kümmern.

---

## Projektstruktur

```
index.html               Einstiegspunkt
app/
  app.js                 Start, Routing, Fehlerseiten
  data.js                Inhalte laden und vereinheitlichen
  store.js               Fortschritt im localStorage
  router.js              Hash-Routing (#/i/<id>/<modus>/<abschnitt>)
  theme.js               Hell/Dunkel
  util.js                DOM-Helfer und Textauszeichnung
  styles.css             gesamtes Design, hell und dunkel
  blocks/                Darstellungs-Bausteine
  questions/             Aufgaben-Bausteine
  views/                 Startseite, Lesen, Üben, Vokabeln, Nachschlagen
  ui/topbar.js           Kopfzeile
content/
  index.json             automatisch erzeugte Inhaltsliste
  python.json            Lernbereich Python
  rsa.json               Lernbereich RSA & Zahlentheorie
tools/build_index.py     baut content/index.json
serve.py                 lokaler Entwicklungsserver
Start.command            Doppelklick-Start für macOS
authoring/               Generator für die beiden Inhaltsdateien + Vorlage
.github/workflows/       GitHub-Pages-Deployment
```

### Inhalte neu erzeugen (nur für die mitgelieferten Bereiche)

`python.json` und `rsa.json` wurden aus den Python-Modulen in `authoring/` erzeugt. Wer sie ändern möchte, kann entweder direkt die JSON-Dateien bearbeiten oder die Module anpassen und neu bauen:

```bash
python3 authoring/build_content.py
python3 tools/build_index.py
```

`build_content.py` prüft die Inhalte vor dem Schreiben (bekannte Block- und Fragetypen, vorhandene Abschnitte, vollständige Lösungen, doppelte IDs). Eigene Dateien in `content/` werden davon nicht angefasst.

---

## Fortschritt zurücksetzen

Der Fortschritt liegt nur im Browser. Zum Zurücksetzen:

- im Modus **Üben** auf „Fortschritt zurücksetzen“ klicken, oder
- im Browser die Website-Daten bzw. den Eintrag `lernwerk.v1` im `localStorage` löschen.

---

## Hinweise

- Die RSA-Beispiele verwenden absichtlich kleine Zahlen. Sie erklären das Verfahren, sind aber **nicht sicher** für echte Nachrichten. Echtes RSA benötigt sehr große Schlüssel und zusätzliche Verfahren (z. B. Padding).
- Die Website braucht JavaScript und einen Browser mit Unterstützung für ES-Module, `color-mix()` und `localStorage` (alle aktuellen Chrome-, Edge-, Firefox- und Safari-Versionen).
- Es werden keine externen Ressourcen geladen. Die Seite funktioniert nach dem ersten Laden auch offline, solange der lokale Server läuft.
