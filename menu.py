"""Hauptmenü, Start des Datenbestands und zentrale Speicherung."""

from pathlib import Path

from stories.budget import budget_dialog, show_budget, show_budget_warnings
from stories.categories import show_categories
from stories.delete import delete_dialog
from stories.edit import edit_dialog
from stories.expenses import expense_dialog
from stories.filters import filter_dialog
from stories.income import income_dialog
from stories.monthly import show_month
from stories.overview import show_transactions
from stories.savings import savings_dialog
from stories.storage import DEFAULT_PATH, empty_data, load_data, save_data
from validation import ask, read_value


MENU = """
==================================
         FINANCE TRACKER
==================================
1. Einnahmen erfassen
2. Ausgaben erfassen
3. Transaktionen anzeigen
4. Transaktionen filtern
5. Transaktionen bearbeiten
6. Transaktionen löschen
7. Ausgaben nach Kategorien
8. Monatsstatistik anzeigen
9. Monatsbudget verwalten
10. Budgetwarnung anzeigen
11. Sparziel verwalten
0. Programm beenden
"""


def copy_data(data):
    """
    Kopiere die Listen und flachen Dictionaries unseres Datenmodells.
    """
    candidate = empty_data()
    for transaction in data["transactions"]:
        candidate["transactions"].append(transaction.copy())
    for month in data["budgets"]:
        candidate["budgets"][month] = data["budgets"][month]
    for goal in data["savings_goals"]:
        candidate["savings_goals"].append(goal.copy())
    candidate["next_transaction_id"] = data["next_transaction_id"]
    candidate["next_goal_id"] = data["next_goal_id"]
    return candidate


def run_menu(data, path):
    """Übernehme Änderungen nur nach erfolgreichem Speichern."""
    print("Bei jeder Eingabe: /zurueck = Hauptmenü, /ende = Beenden.")
    while True:
        print(MENU)
        try:
            choice = ask("Auswahl:")
            if choice == "0":
                return
            candidate = copy_data(data)
            months = []
            if choice == "1":
                income_dialog(candidate)
            elif choice == "2":
                months = expense_dialog(candidate)
            elif choice == "3":
                show_transactions(candidate["transactions"])
            elif choice == "4":
                filter_dialog(candidate["transactions"])
            elif choice == "5":
                months = edit_dialog(candidate)
            elif choice == "6":
                delete_dialog(candidate)
            elif choice == "7":
                show_categories(candidate["transactions"])
            elif choice == "8":
                show_month(candidate["transactions"])
            elif choice == "9":
                budget_dialog(candidate)
            elif choice == "10":
                month = read_value("Monat (YYYY-MM):", "month")
                show_budget(candidate, month)
            elif choice == "11":
                savings_dialog(candidate)
            else:
                print("Ungültige Menüoption.")
            if candidate != data:
                save_data(candidate, path)
                data = candidate
                print("Änderung gespeichert.")
                show_budget_warnings(data, months)
        except InterruptedError:
            print("Vorgang abgebrochen; keine Änderung übernommen.")
        except (OSError, ValueError) as error:
            print("Vorgang fehlgeschlagen; keine Änderung übernommen:", error)


def start_application(path=DEFAULT_PATH):
    """Lade den Bestand sicher und starte die Menüschleife."""
    try:
        data = load_data(path)
    except (OSError, ValueError) as error:
        print("Datendatei konnte nicht geladen werden:", error)
        print("Start abgebrochen. Vorhandene Datei bleibt unverändert.")
        return 1
    print("KI-unterstützte Lernreferenz – keine studentische Abgabe.")
    print("Datendatei:", Path(path).resolve())
    try:
        run_menu(data, path)
    except (EOFError, KeyboardInterrupt):
        print("\nEingabe beendet. Laufender Vorgang wurde abgebrochen.")
    print("Auf Wiedersehen. Bestätigte Änderungen sind gespeichert.")
    return 0


