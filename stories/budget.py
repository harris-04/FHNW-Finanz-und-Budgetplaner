#Verantwortlichkeit: Ashmitha
# US 9 - Monatliches Budget festlegen und anzeigen.

from stories.monthly import monthly_statistics
from stories.warnings import warning_message, warning_needed
from input_helpers import (read_amount, read_choice, read_value)
from validation import (format_money, require_integer, validate_month)


def set_budget(data, month, amount):
    # Lege ein positives Monatsbudget an oder ersetze es."""
    validate_month(month)
    require_integer(amount)
    data["budgets"][month] = amount


def budget_status(data, month):
    # Berechne Restbudget und Warnung ohne Gleitkommazahlen."""
    validate_month(month)
    if month not in data["budgets"]:
        return None
    limit = data["budgets"][month]
    spent = monthly_statistics(data["transactions"], month)["expenses"]
    message = warning_message(spent, limit)
    return {
        "budget": limit, "spent": spent, "remaining": limit - spent,
        "message": message,
    }


def show_budget(data, month):
    # Zeige Budget, tatsächliche Ausgaben, Rest und Warnung."""
    result = budget_status(data, month)
    print("MONATSBUDGET –", month)
    if result is None:
        print("Für diesen Monat ist kein Budget festgelegt.")
        return
    print("Budget:", format_money(result["budget"]))
    print("Ausgaben:", format_money(result["spent"]))
    print("Verbleibendes Budget:", format_money(result["remaining"]))
    print(result["message"])


def budget_dialog(data):
    # Lege ein Budget fest, ändere es oder zeige es an."""
    print("1. Budget festlegen/ändern\n2. Budget anzeigen\n0. Zurück")
    choice = read_choice("Auswahl:", ("0", "1", "2"))
    if choice == "0":
        return
    month = read_value("Monat (YYYY-MM):", "month")
    if choice == "1":
        set_budget(data, month, read_amount("Monatsbudget"))
    show_budget(data, month)


def show_budget_warnings(data, months):
    #Warne für betroffene Monate anhand des gespeicherten Bestands."""
    for month in months:
        result = budget_status(data, month)
        if result is None:
            continue
        if warning_needed(result["spent"], result["budget"]):
            print(f"\n!!! BUDGETWARNUNG – {month} !!!")
            show_budget(data, month)
