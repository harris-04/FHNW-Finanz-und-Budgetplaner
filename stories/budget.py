# Verantwortlichkeit: Ashmitha
# US 9 – Monatsbudget verwalten
# US 10 – Budgetwarnungen

from stories.monthly import monthly_statistics
from constants import BUDGET_WARNING_PERCENT
from input_helpers import (read_amount, read_choice, read_value)
from validation import (format_money, require_integer, validate_month)

def is_budget_warning_needed(spent, limit):
    #Prüfe die Warnschwelle exakt mit ganzzahligen Rappen.
    return spent * 100 >= limit * BUDGET_WARNING_PERCENT


def get_budget_warning_message(spent, limit):
    #Bestimme die bisherige Meldung für ein vorhandenes Budget.
    if spent > limit:
        return "Budget überschritten"
    if spent == limit:
        return "Budget vollständig erreicht"
    if is_budget_warning_needed(spent, limit):
        return "Budget fast erreicht"
    return "Budget im normalen Bereich"

def set_budget(data, month, amount):
    # Lege ein positives Monatsbudget an oder ersetze es."""
    validate_month(month)
    require_integer(amount)
    data["budgets"][month] = amount


def calculate_budget_status(data, month):
    # Berechne Restbudget und Warnung ohne Gleitkommazahlen."""
    validate_month(month)
    if month not in data["budgets"]:
        return None
    limit = data["budgets"][month]
    spent = monthly_statistics(data["transactions"], month)["expenses"]
    message = get_budget_warning_message(spent, limit)
    return {
        "budget": limit, "spent": spent, "remaining": limit - spent,
        "message": message,
    }


def show_budget(data, month):
    # Zeige Budget, tatsächliche Ausgaben, Rest und Warnung."""
    result = calculate_budget_status(data, month)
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
        result = calculate_budget_status(data, month)
        if result is None:
            continue
        if is_budget_warning_needed(result["spent"], result["budget"]):
            print(f"\n!!! BUDGETWARNUNG – {month} !!!")
            show_budget(data, month)
