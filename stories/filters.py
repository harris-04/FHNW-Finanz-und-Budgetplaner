# Verantwortlichkeit: Harris


from stories.overview import show_transactions
from input_helpers import (read_category, read_choice, read_transaction_type, read_value) 
from validation import (validate_category, validate_date, validate_month, validate_type,)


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
            if item["type"] != "expense" or item["category"] != category:
                continue
        result.append(item)
    return result


def read_period():
    # Fragt den Benutzer nach einem Start- und Enddatum.
    while True:
        start = read_value("Von (YYYY-MM-DD):", "date")
        end = read_value("Bis (YYYY-MM-DD):", "date")
        if end >= start:
            return start, end
        print("Enddatum darf nicht vor dem Startdatum liegen.")


def filter_dialog(items):
    # Zeigt das Filter-Menü an und führt den gewählten Filter aus.
    while True:
        print("\n1. Nach Monat filtern\n2. Nach Zeitraum filtern")
        print("3. Nach Kategorie filtern\n4. Nach Transaktionstyp filtern")
        print("5. Zeitraum und Kategorie kombinieren\n0. Zurück")
        choice = read_choice("Filter:", ("0", "1", "2", "3", "4", "5"))
        if choice == "0":
            return
        if choice == "1":
            month = read_value("Monat (YYYY-MM):", "month")
            result = filter_transactions(items, month=month)
        elif choice == "2":
            start, end = read_period()
            result = filter_transactions(items, start=start, end=end)
        elif choice == "3":
            category = read_category()
            result = filter_transactions(items, category=category)
        elif choice == "4":
            kind = read_transaction_type()
            result = filter_transactions(items, kind=kind)
        else:
            start, end = read_period()
            category = read_category()
            result = filter_transactions(
                items, start=start, end=end, category=category,
            )
        show_transactions(result)


    

