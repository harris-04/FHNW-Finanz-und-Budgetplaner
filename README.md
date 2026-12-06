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

Unter Windows entsprechend `py -3 main.py --data data/testdaten.json` verwenden. Die Datendatei wird bei der ersten erfolgreichen Änderung angelegt. Der Ordner `data/` muss nicht vorab vorhanden sein; beim Speichern erstellt die Anwendung fehlende Unterordner bei Bedarf.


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

Mit **`0`** wird ein Menü verlassen beziehungsweise das Programm beendet. Bei Eingabeaufforderungen bricht **`/zurueck`** die aktuelle Eingabe ab; mit **`/ende`** wird das Programm beendet.

### Beispiel: Eine Ausgabe erfassen

1. Im Hauptmenü **`2`** auswählen.
2. Das Datum eingeben, beispielsweise `2026-11-20`.
3. Den Betrag als `45.90` oder `45,90` eingeben.
4. Eine Kategorie auswählen, beispielsweise **Essen**.
5. Die Beschreibung `Mittagessen` eingeben.
6. Anschliessend unter Menüpunkt **`3`** die gespeicherte Transaktion anzeigen.

Ein möglicher Auszug aus der Ausgabe:

```text
ID1 | 2026-11-20 | Ausgabe | 4'590 Rp. (CHF 45.90) | Essen | Mittagessen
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

Unser Programm ist in mehrere Python-Module aufgeteilt. Die Module sind nach ihren jeweiligen Aufgaben gruppiert, damit der Code übersichtlich und verständlich bleibt.

Die `main.py` startet die Anwendung. Die `menu.py` stellt das Hauptmenü bereit und ruft die einzelnen Programmfunktionen auf.

### Projektstruktur

```text
FHNW-Finanz-und-Budgetplaner/
├── main.py
├── menu.py
├── core/
│   ├── __init__.py
│   ├── constants.py
│   ├── validation.py
│   ├── input_helpers.py
│   └── file_storage.py
├── transactions/
│   ├── __init__.py
│   ├── transaction_core.py
│   ├── income.py
│   ├── expenses.py
│   ├── edit.py
│   └── delete.py
├── reports/
│   ├── __init__.py
│   ├── overview.py
│   ├── categories.py
│   └── analysis.py
├── planning/
│   ├── __init__.py
│   ├── budget.py
│   └── savings.py
├── README.md
└── .gitignore
```

### Aufgaben der Module

| Modul | Aufgabe |
|---|---|
| `main.py` | Startet das Programm. |
| `menu.py` | Zeigt das Hauptmenü an und verarbeitet die Menüauswahl. |
| `core/constants.py` | Enthält gemeinsam verwendete feste Werte, beispielsweise Transaktionstypen und Kategorien. |
| `core/validation.py` | Überprüft Datumsangaben, Geldbeträge und andere Werte. |
| `core/input_helpers.py` | Fragt die benötigten Angaben über die Konsole ab. |
| `core/file_storage.py` | Speichert und lädt die Finanzdaten im JSON-Format. |
| `transactions/transaction_core.py` | Enthält gemeinsame Funktionen zum Erstellen und Suchen von Transaktionen. |
| `transactions/` | Enthält Funktionen zum Erfassen, Bearbeiten und Löschen von Transaktionen. |
| `reports/` | Enthält Transaktionsübersichten, Filter, Kategorienauswertungen und Monatsstatistiken. |
| `planning/` | Enthält die Budgetverwaltung, Budgetwarnungen und Sparziele. |

Das Package `core/` enthält gemeinsam benötigte Grundlagen wie Konstanten, Eingaben, Validierung und Speicherung. In `transactions/` sind die Funktionen zur Verwaltung von Transaktionen und die gemeinsame Transaktionslogik zusammengefasst.

### Trennung von Eingabe, Validierung und Speicherung

Die Anwendung unterscheidet zwischen drei Aufgaben:

- **Eingabe:** `input_helpers.py` fragt Angaben vom Benutzer ab.
- **Validierung:** `validation.py` überprüft, ob diese Angaben gültig sind.
- **Speicherung:** `file_storage.py` speichert die Daten dauerhaft in einer JSON-Datei und lädt sie beim Programmstart.

Durch diese Aufteilung haben die einzelnen Module klar definierte Aufgaben. Gemeinsam benötigte Funktionen können von mehreren Modulen verwendet werden.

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
- Der Ordner `data/` ist in `.gitignore` eingetragen, damit neue lokale Finanz- und Testdaten nicht versehentlich versioniert werden. Bereits von Git verfolgte Dateien werden dadurch nicht automatisch entfernt.

## Tests

Die Anwendung wurde manuell über die Kommandozeile getestet. Zu den durchgeführten Prüfungen gehören:

- Erfassen und Anzeigen von Einnahmen und Ausgaben
- Filtern nach Monat, Zeitraum, Kategorie, Transaktionstyp sowie Zeitraum und Kategorie kombiniert
- Löschen einer Transaktion mit anschliessender Kontrolle der Transaktionsübersicht
- Berechnung der Monatsstatistik anhand von Testeinnahmen und Testausgaben
- Anzeigen der Kategorienübersicht und des Budgetstatus nach der Modulumstrukturierung
- Speichern und erneutes Laden von Daten nach vollständigem Programmneustart

### Manuellen Speichertest wiederholen

Das Programm mit einer separaten Testdatei starten:

```bash
python3 main.py --data data/testdaten.json
```

Eine Einnahme erfassen, das Programm mit Menüpunkt `0` beenden und mit demselben Befehl erneut starten. Unter Menüpunkt `3` muss die zuvor erfasste Einnahme weiterhin angezeigt werden.

Die beschriebenen Funktionen wurden im Programm über das Menü ausprobiert.

## Projektteam und Aufgabenteilung

Das Projekt wird von drei Studierenden bearbeitet. Die folgende Tabelle beschreibt die vereinbarten fachlichen Verantwortlichkeiten; die tatsächlich geleistete Arbeit ist anhand der GitHub-Historie nachvollziehbar.

| Teammitglied | User Stories | Schwerpunkt |
|---|---|---|
| **Ashmitha** | US 1, US 5, US 9, US 10 | Einnahmen, Transaktionen bearbeiten, Budget und Warnungen |
| **Akshigan** | US 2, US 3, US 7, US 11 | Ausgaben, Anzeige, Kategorien und Sparziele |
| **Harris** | US 4, US 6, US 8, US 12 | Filter, Löschen, Monatsstatistik und Speicherung |

Die gemeinsame Entwicklung betrifft insbesondere Datenmodell, Eingabevalidierung, Transaktionslogik, Menüintegration, Tests und Dokumentation. Für die Zusammenarbeit verwenden wir Git-Branches und Pull Requests. Die tatsächlichen Beiträge lassen sich anhand der Commits und Pull Requests nachvollziehen.

### Änderung der Gruppenzusammensetzung

Das Projekt wurde ursprünglich mit vier Gruppenmitgliedern gestartet. Im Verlauf des Projekts hat Marta die Gruppe verlassen, weshalb wir die Aufgabenverteilung entsprechend anpassen mussten.

Wir haben uns entschieden, den ursprünglichen Projektumfang von zwölf User Stories beizubehalten. Die drei ursprünglich Marta zugeteilten User Stories wurden wie folgt auf die verbleibenden Gruppenmitglieder verteilt:

| User Story | Neue verantwortliche Person |
|---|---|
| US 2 – Ausgaben erfassen | Akshigan |
| US 6 – Transaktionen löschen | Harris |
| US 10 – Budgetwarnungen | Ashmitha |

Damit ist jedes der drei verbleibenden Gruppenmitglieder für vier User Stories verantwortlich.

Die Neuverteilung erfolgte unter Berücksichtigung der bestehenden Funktionen und ihrer Abhängigkeiten, sodass zusammengehörende Aufgaben möglichst sinnvoll zugeordnet werden konnten.

## Verwendete Quellen und Hilfsmittel

Bei der Entwicklung unseres Finanz- und Budgetplaners wurden folgende Quellen und Hilfsmittel verwendet:

| Quelle / Hilfsmittel | Verwendungszweck |
|---|---|
| FHNW-Unterrichtsunterlagen und Jupyter Notebooks | Grundlage für die verwendeten Python-Konzepte und Programmiertechniken. |
| [W3Schools – Python Tutorial](https://www.w3schools.com/python/) | Nachschlagen von Python-Funktionen, Syntax und Anwendungsbeispielen. |
| [PizzaRP – Referenzprojekt der FHNW](https://github.com/Python-Foundations-Programming/PizzaRP-Pizzeria-Reference-Project) | Orientierung bezüglich Projektaufbau und Modulstruktur. |
| [ChatGPT (OpenAI)](https://chatgpt.com/) | Erklärungen zu Python-Konzepten, Codevorschläge, Unterstützung bei der Fehlersuche, Verbesserung der Programmstruktur und Dokumentation. |
| Visual Studio Code | Entwicklung, Bearbeitung und Testen des Programmcodes. |
| Git und GitHub | Versionsverwaltung, Zusammenarbeit im Team und Dokumentation der einzelnen Projektbeiträge. |

Die KI-gestützten Vorschläge wurden im weiteren Entwicklungsverlauf überprüft, teilweise übernommen und angepasst. Die Anwendung wurde anhand der User Stories und des Coaching-Feedbacks weiterentwickelt und getestet.

## Bekannte Grenzen

- Das Programm ist eine **lokale Konsolenanwendung** ohne grafische Oberfläche.
- Es ist für die Verwaltung eines lokalen Datenbestands ausgelegt, nicht für die gleichzeitige Bearbeitung durch mehrere Personen.
- Finanzdaten werden **nicht verschlüsselt**; sensible echte Daten sollten deshalb nicht in einem öffentlich zugänglichen Repository gespeichert werden.
- Es werden keine Bankkonten verbunden und keine Transaktionen automatisch importiert.
- Ein Monatsüberschuss ist kein vollständiger Kontostand; Sparziele werden manuell gepflegt.
- JSON-Datensätze sind auf die definierte Projektstruktur ausgelegt. Nicht jede beliebige externe oder manipulierte JSON-Datei wird unterstützt.


*FHNW · Grundlagen Programmieren · Herbstsemester 2026*
