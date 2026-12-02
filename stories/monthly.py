# Verantwortlichkeit: Harris


from stories.filters import filter_transactions
from input_helpers import read_value
from validation import format_money, validate_month


def monthly_statistics(items, month):
    # Berechnet Einnahmen, Ausgaben und den Überschuss (Einnahmen - Ausgaben) für einen Monat in Rappen.
    income = 0
    expenses = 0
    for item in filter_transactions(items, month=month):
        if item ["type"] == "income":
            income += item["amount_rappen"]
        else:
            expenses += item["amount_rappen"]
    return {
        "income": income, "expenses": expenses,
        "surplus": income - expenses,
    }


def show_month(items):
    # Fragt einen Monat (YYYY-MM) ab und gibt Einnahmen, Ausgaben sowie den Überschuss in der Konsole aus.
    month = read_value("Monat (YYYY-MM):", "month")
    result = monthly_statistics(items, month)
    print("MONATSSTATISTIK -", month)
    print("Einnahmnen:", format_money(result["income"]))
    print("Ausgaben:", format_money(result["expenses"]))
    print("Monatsüberschuss:", format_money(result["surplus"]))



