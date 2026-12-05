#Zuständigkeit: Harris, Ashmitha, Akshigan
# Hauptmenü, Start des Datenbestands und zentrale Speicherung."""

from pathlib import Path

from planning.budget import manage_budget, show_budget, show_budget_warnings
from reports.categories import show_categories
from transactions.delete import delete_transaction_from_menu
from transactions.edit import edit_transaction_from_menu
from transactions.expenses import enter_expense
from reports.analysis import show_filter_menu, show_monthly_statistics
from transactions.income import enter_income
from reports.overview import show_transactions
from planning.savings import manage_savings_goals
from core.file_storage import DEFAULT_PATH, create_empty_data, load_data, save_data
from core.input_helpers import ask_user, read_month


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
    candidate = create_empty_data()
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
            choice = ask_user("Auswahl:")
            if choice == "0":
                return
            candidate = copy_data(data)
            months = []
            if choice == "1":
                enter_income(candidate)
            elif choice == "2":
                months = enter_expense(candidate)
            elif choice == "3":
                show_transactions(candidate["transactions"])
            elif choice == "4":
                show_filter_menu(candidate["transactions"])
            elif choice == "5":
                months = edit_transaction_from_menu(candidate)
            elif choice == "6":
                delete_transaction_from_menu(candidate)
            elif choice == "7":
                show_categories(candidate["transactions"])
            elif choice == "8":
                show_monthly_statistics(candidate["transactions"])
            elif choice == "9":
                manage_budget(candidate)
            elif choice == "10":
                month = read_month("Monat (YYYY-MM):")
                show_budget(candidate, month)
            elif choice == "11":
                manage_savings_goals(candidate)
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
    print("Datendatei:", Path(path).resolve())
    try:
        run_menu(data, path)
    except (EOFError, KeyboardInterrupt):
        print("\nEingabe beendet. Laufender Vorgang wurde abgebrochen.")
    print("Auf Wiedersehen. Bestätigte Änderungen sind gespeichert.")
    return 0


