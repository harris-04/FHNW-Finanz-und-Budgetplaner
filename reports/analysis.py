# Verantwortlichkeit: Harris


from reports.overview import show_transactions
from core.input_helpers import read_category, read_choice, read_date_range, read_month, read_transaction_type
from core.validation import format_money, validate_category, validate_date, validate_month, validate_type
from core.constants import INCOME_TYPE, EXPENSE_TYPE


def filter_transactions(items, month=None, start=None, end=None,
                        category=None, kind=None):
    # Filtert Transaktionen nach den angegebenen Kriterien (Start- und Enddatum eingeschlossen).
    if month is not None:
        validate_month(month)
    if start is not None:
        validate_date(start)
    if end is not None:
        validate_date(end)
    if start is not None and end is not None and end < start:
        raise ValueError("Enddatum darf nicht vor dem Startdatum liegen.")
    if category is not None:
        validate_category(category)
    if kind is not None:
        validate_type(kind)
    result = []
    for item in items:
        if month is not None and item["date"][:7] != month:
            continue
        if start is not None and item["date"] < start:
            continue
        if end is not None and item["date"] > end:
            continue
        if kind is not None and item["type"] != kind:
            continue
        if category is not None:
            if item["type"] != EXPENSE_TYPE or item["category"] != category:
                continue
        result.append(item)
    return result


def show_filter_menu(items):
    # Zeigt das Filter-Menü an und führt den gewählten Filter aus.
    while True:
        print("\n1. Nach Monat filtern\n2. Nach Zeitraum filtern")
        print("3. Nach Kategorie filtern\n4. Nach Transaktionstyp filtern")
        print("5. Zeitraum und Kategorie kombinieren\n0. Zurück")
        choice = read_choice("Filter:", ("0", "1", "2", "3", "4", "5"))
        if choice == "0":
            return
        if choice == "1":
            month = read_month("Monat (YYYY-MM):")
            result = filter_transactions(items, month=month)
        elif choice == "2":
            start, end = read_date_range()
            result = filter_transactions(items, start=start, end=end)
        elif choice == "3":
            category = read_category()
            result = filter_transactions(items, category=category)
        elif choice == "4":
            kind = read_transaction_type()
            result = filter_transactions(items, kind=kind)
        else:
            start, end = read_date_range()
            category = read_category()
            result = filter_transactions(
                items, start=start, end=end, category=category,
            )
        show_transactions(result)


def monthly_statistics(items, month):
    # Berechnet Einnahmen, Ausgaben und Überschuss für einen Monat.
    income = 0
    expenses = 0

    for item in filter_transactions(items, month=month):
        if item["type"] == INCOME_TYPE:
            income += item["amount_rappen"]
        else:
            expenses += item["amount_rappen"]

    return {
        "income": income,
        "expenses": expenses,
        "surplus": income - expenses,
    }


def show_monthly_statistics(items):
    # Zeigt die Monatsstatistik in der Konsole an.
    month = read_month("Monat (YYYY-MM):")
    result = monthly_statistics(items, month)

    print("MONATSSTATISTIK -", month)
    print("Einnahmen:", format_money(result["income"]))
    print("Ausgaben:", format_money(result["expenses"]))
    print("Monatsüberschuss:", format_money(result["surplus"]))

