# Finance Tracker

**Persönliche Finanzübersicht und Budgetplanung mit Python**  
FHNW · BSc Wirtschaftsinformatik · Grundlagen Programmieren · Herbstsemester 2026

## Projektüberblick

Der **Finance Tracker** ist eine interaktive Kommandozeilenanwendung (CLI), mit der Einnahmen und Ausgaben erfasst, ausgewertet und dauerhaft gespeichert werden können. Zusätzlich unterstützt das Programm Monatsbudgets, Budgetwarnungen und persönliche Sparziele.

**Unser Ziel:** Eine einfach bedienbare Finanzübersicht entwickeln und dabei zentrale Python-Grundlagen praktisch anwenden: Funktionen, Bedingungen, Schleifen, Listen, Dictionaries, Module, Datenvalidierung sowie Dateiverarbeitung und Fehlerbehandlung.

Die Anwendung läuft lokal, benötigt keine Internetverbindung und verwendet keine externen Python-Pakete.

## Voraussetzungen und Programmstart

- **Python 3.12 oder neuer**
- Ein Terminal, z. B. in **Visual Studio Code**
- Keine zusätzliche Installation über `pip` notwendig

1. Das GitHub-Repository klonen oder als ZIP herunterladen und entpacken.
2. In VS Code den Projektordner öffnen, in dem `main.py` liegt.
3. Ein Terminal in diesem Ordner öffnen und das Programm starten.

**macOS / Linux:**

```bash
python3 main.py
```

**Windows (PowerShell):**

```powershell
py -3 main.py
```

Die aktuell verwendete Python-Version lässt sich mit `python3 --version` bzw. `py -3 --version` überprüfen.

### Eigene Testdatei verwenden

Standardmässig speichert die Anwendung unter `data/finance_data.json`. Für Tests oder eine Demonstration kann ein anderer Datenpfad angegeben werden:

```bash
python3 main.py --data data/testdaten.json
```

Unter Windows entsprechend `py -3 main.py --data data/testdaten.json` verwenden. Die Datei wird bei der ersten erfolgreichen Änderung angelegt. Der Ordner `data/` muss im Projekt vorhanden sein; die Anwendung erstellt fehlende Unterordner bei Bedarf.

### Demonstration mit fiktiven Daten

Wenn die Datei `demo.py` im Repository enthalten ist, kann eine **separate** Demodatei erzeugt und geöffnet werden, ohne die normalen Finanzdaten zu verändern:

```bash
python3 demo.py --output data/demo_muster.json
python3 main.py --data data/demo_muster.json
```

Für einen neuen Demolauf einen neuen Dateinamen wählen: `demo.py` überschreibt bewusst keine bestehende Datei.

## Funktionen und User Stories

Alle wesentlichen Funktionen sind über das Hauptmenü erreichbar:

| Menü | User Story | Funktion |
|:---:|---|---|
| 1 | **US 1 – Einnahmen erfassen** | Einnahmen mit Datum, Betrag und Beschreibung hinzufügen |
| 2 | **US 2 – Ausgaben erfassen** | Ausgaben mit Datum, Betrag, Beschreibung und Kategorie hinzufügen |
| 3 | **US 3 – Transaktionen anzeigen** | Alle bisherigen Einnahmen und Ausgaben mit eindeutiger ID anzeigen |
| 4 | **US 4 – Transaktionen filtern** | Nach Monat, Zeitraum, Kategorie, Typ oder kombiniert filtern |
| 5 | **US 5 – Transaktionen bearbeiten** | Vorhandene Einträge über ihre ID korrigieren |
| 6 | **US 6 – Transaktionen löschen** | Einträge nach Bestätigung entfernen |
| 7 | **US 7 – Ausgaben nach Kategorien** | Ausgabensummen nach Kategorien anzeigen |
| 8 | **US 8 – Monatsstatistik** | Einnahmen, Ausgaben und Monatsüberschuss berechnen |
| 9 | **US 9 – Monatsbudget verwalten** | Budget für einen Monat festlegen, ändern und anzeigen |
| 10 | **US 10 – Budgetwarnungen** | Budgetauslastung und Warnungen anzeigen |
| 11 | **US 11 – Sparziele** | Sparziele erfassen sowie Fortschritt und Restbetrag anzeigen |
| Automatisch | **US 12 – Daten speichern** | Änderungen als JSON speichern und beim nächsten Start laden |

Mit **`0`** wird ein Menü verlassen beziehungsweise das Programm beendet. Bei Eingabeaufforderungen führt **`/zurueck`** zum Hauptmenü; mit **`/ende`** wird das Programm beendet.

### Beispiel: Eine Ausgabe erfassen

1. Im Hauptmenü **`2`** auswählen.
2. Das Datum eingeben, beispielsweise `2026-11-20`.
3. Den Betrag als `45.90` oder `45,90` eingeben.
4. Eine Kategorie auswählen, beispielsweise **Essen**.
5. Die Beschreibung `Mittagessen` eingeben.
6. Anschliessend unter Menüpunkt **`3`** die gespeicherte Transaktion anzeigen.

Ein möglicher Auszug aus der Ausgabe:

```text
ID 1 | 2026-11-20 | Ausgabe | 4'590 Rp. (CHF 45.90) | Essen | Mittagessen
```

Die Meldung **«Änderung gespeichert.»** bestätigt eine erfolgreich gespeicherte Änderung. Beim Neustart wird die Transaktion aus der JSON-Datei wieder geladen.

## Fachliche Regeln und Berechnungen

**Geldbeträge:** Intern werden alle Geldwerte als ganze **Rappen (`int`)** verarbeitet. `45.90` CHF entspricht `4590` Rappen. Dadurch entstehen bei der Addition und Subtraktion keine typischen Rundungsprobleme von `float`-Geldbeträgen. Eingaben erlauben höchstens zwei Nachkommastellen.

**Datum:** Transaktionen verwenden `YYYY-MM-DD`, Monatsbudgets und Monatsstatistiken `YYYY-MM`. Die Gültigkeit eines Kalenderdatums wird geprüft; Zeitraumgrenzen werden eingeschlossen.

**Kategorien:** Essen, Kleidung, Freizeit, Transport, Wohnen, Gesundheit und Sonstiges. Die Kategorienauswertung berücksichtigt ausschliesslich Ausgaben.

**Monatsstatistik:**

```text
Monatsüberschuss = Monatseinnahmen - Monatsausgaben
```

Der Monatsüberschuss ist **kein Bankkontostand**, da kein Anfangssaldo berücksichtigt wird.

**Budgetwarnungen:** Die Anwendung vergleicht die Ausgaben eines Monats mit dem für diesen Monat festgelegten Budget:

| Budgetauslastung | Bedeutung |
|---|---|
| Unter 80 % | Keine Warnung |
| Ab 80 %, aber unter 100 % | Budget fast erreicht |
| Genau 100 % | Budget erreicht |
| Über 100 % | Budget überschritten |

Ab 80 % erscheint nach dem erfolgreichen Speichern einer relevanten Ausgabe beziehungsweise Bearbeitung automatisch eine Warnung. Eine manuelle Abfrage ist über Menüpunkt **`10`** möglich.

**Sparziele:** Für jedes Sparziel werden Zielbetrag und bisher gesparter Betrag separat erfasst. Der Fortschritt wird prozentual angezeigt. Die Aktualisierung eines Sparziels erzeugt **keine automatische Einnahme oder Ausgabe**.

## Technischer Aufbau

Das Programm besteht aus mehreren kleinen Python-Modulen. `main.py` dient nur zum Starten; `menu.py` steuert das Hauptmenü. Die einzelnen User Stories sind in `stories/` getrennt.

```text
projektordner/
├── main.py                 # Programmstart (ca. 31 Zeilen in der Referenz)
├── menu.py                 # Hauptmenü und Aufruf der Story-Funktionen
├── validation.py           # Eingabe- und Datenvalidierung
├── transaction_core.py     # Gemeinsame Transaktionslogik und IDs
├── stories/
│   ├── income.py           # US 1
│   ├── expenses.py         # US 2
│   ├── overview.py         # US 3
│   ├── filters.py          # US 4
│   ├── edit.py             # US 5
│   ├── delete.py           # US 6
│   ├── categories.py       # US 7
│   ├── monthly.py          # US 8
│   ├── budget.py           # US 9
│   ├── warnings.py         # US 10
│   ├── savings.py          # US 11
│   └── storage.py          # US 12
├── demo.py                 # Optionale fiktive Demodaten
├── examples/                # Beispieldaten
├── data/                    # Lokale Finanzdaten (nicht veröffentlichen)
├── tests/                  # Automatisierte Tests
├── learning_tests/         # Einfache Lernbeispiele
├── docs/                   # Ergänzende Projektdokumentation
├── README.md
└── .gitignore
```

**Zusammenarbeit der Module:** `main.py` startet `menu.py`. Das Menü ruft die Story-Funktionen auf. `validation.py` überprüft Eingaben, `transaction_core.py` stellt gemeinsam benötigte Transaktionsfunktionen bereit und `stories/storage.py` übernimmt die dauerhafte Speicherung.

### Datenmodell

Die wichtigsten Daten werden in Listen und Dictionaries organisiert:

```python
{
    "transactions": [],
    "budgets": {},
    "savings_goals": [],
    "next_transaction_id": 1,
    "next_goal_id": 1
}
```

Jede Transaktion besitzt eine eindeutige ID, einen Typ (`income` oder `expense`), ein Datum, einen Betrag in Rappen, eine Kategorie und eine Beschreibung. Gelöschte IDs werden nicht erneut vergeben.

### Speicherung und Fehlerbehandlung

- Die Daten werden in einer **JSON-Datei** gespeichert und beim Programmstart geladen.
- Eine fehlende Datendatei ist beim ersten Start normal; es wird mit einem leeren Datenbestand begonnen.
- Ungültige Eingaben und beschädigte Datendateien werden erkannt und mit verständlichen Meldungen behandelt.
- Beim Speichern wird zuerst eine temporäre Datei geschrieben und geschlossen; erst danach ersetzt sie die bestehende Datei.
- Änderungen werden erst nach erfolgreicher Speicherung in den aktiven Datenbestand übernommen.
- Persönliche Finanzdaten werden über `.gitignore` vom GitHub-Repository ausgeschlossen.

## Qualitätssicherung und Tests

Wir prüfen die Funktionen anhand normaler Anwendungsfälle und Grenzfälle, beispielsweise ungültige Beträge, falsche Daten, nicht vorhandene Transaktions-IDs, Budgetgrenzen und das erneute Laden gespeicherter Daten.

**Automatisierte Tests ausführen** (sofern der Ordner `tests/` im Repository enthalten ist):

```bash
python3 -m unittest discover -s tests -v
```

**Einfache Lern- und Funktionstests ausführen** (sofern `learning_tests/` vorhanden ist):

```bash
python3 -m learning_tests
```

Unter Windows kann `python3` durch `py -3` ersetzt werden.

Für die Abnahme ist zusätzlich ein manueller End-to-End-Test vorgesehen: Einnahme erfassen → Ausgabe erfassen → anzeigen → filtern → bearbeiten → Monatsstatistik prüfen → Budgetwarnung auslösen → Sparziel aktualisieren → löschen → Programm neu starten und gespeicherte Daten kontrollieren.

Die Ergebnisse der **tatsächlich im Gruppenrepository ausgeführten Tests** sind im Projekt-Testprotokoll zu dokumentieren. Testzahlen aus einer separaten KI-Lernreferenz gelten nicht als Nachweis für das Gruppenprojekt.

## Projektteam und Aufgabenteilung

Das Projekt wird von drei Studierenden bearbeitet. Die folgende Tabelle beschreibt die vereinbarten fachlichen Verantwortlichkeiten; die tatsächlich geleistete Arbeit ist anhand der GitHub-Historie nachvollziehbar.

| Teammitglied | User Stories | Schwerpunkt |
|---|---|---|
| **Ashmitha** | US 1, US 5, US 9, US 10 | Einnahmen, Transaktionen bearbeiten, Budget und Warnungen |
| **Akshigan** | US 2, US 3, US 7, US 11 | Ausgaben, Anzeige, Kategorien und Sparziele |
| **Harris** | US 4, US 6, US 8, US 12 | Filter, Löschen, Monatsstatistik und Speicherung |

Die gemeinsame Entwicklung betrifft insbesondere Datenmodell, Eingabevalidierung, Transaktionslogik, Menüintegration, Tests und Dokumentation. Änderungen sollen schrittweise in eigenen Git-Branches erarbeitet, geprüft und in den Hauptbranch integriert werden. Commit- und Pull-Request-Verlauf dokumentieren die tatsächlichen Beiträge.

## Bekannte Grenzen

- Das Programm ist eine **lokale Konsolenanwendung** ohne grafische Oberfläche.
- Es ist für die Verwaltung eines lokalen Datenbestands ausgelegt, nicht für die gleichzeitige Bearbeitung durch mehrere Personen.
- Finanzdaten werden **nicht verschlüsselt**; sensible echte Daten sollten deshalb nicht in einem öffentlich zugänglichen Repository gespeichert werden.
- Es werden keine Bankkonten verbunden und keine Transaktionen automatisch importiert.
- Ein Monatsüberschuss ist kein vollständiger Kontostand; Sparziele werden manuell gepflegt.
- JSON-Datensätze sind auf die definierte Projektstruktur ausgelegt. Nicht jede beliebige externe oder manipulierte JSON-Datei wird unterstützt.


*FHNW · Grundlagen Programmieren · Herbstsemester 2026*
