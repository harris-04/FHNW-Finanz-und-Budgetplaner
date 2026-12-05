# Zuständigkeit: Harris, Ashmitha, Akshigan
# Gemeinsame Transaktionsprüfung, ID-Vergabe und Suche.

from core.constants import EXPENSE_TYPE, INCOME_CATEGORY
from core.validation import (
    require_integer, validate_category, validate_date, validate_text,
    validate_type,
)

def create_transaction(identifier, kind, day, amount, category, description):
    # Erzeuge eine vollständig geprüfte Transaktion.
    require_integer(identifier)
    validate_type(kind)
    validate_date(day)
    require_integer(amount)
    description = validate_text(description)
    if kind == EXPENSE_TYPE:
        validate_category(category)
    elif category != INCOME_CATEGORY:
        raise ValueError("Einnahmen verwenden die Kategorie Einnahmen.")
    return {
        "id": identifier, "type": kind, "date": day,
        "amount_rappen": amount, "category": category,
        "description": description,
    }


def add_transaction(data, kind, day, amount, category, description):
    # Füge eine Transaktion mit einer noch nie verwendeten ID hinzu.
    identifier = data["next_transaction_id"]
    item = create_transaction(
        identifier, kind, day, amount, category, description,
    )
    data["transactions"].append(item)
    data["next_transaction_id"] += 1
    return identifier


def find_transaction(data, identifier):
    # Finde eine ID oder melde, dass sie nicht existiert.
    require_integer(identifier)
    for item in data["transactions"]:
        if item["id"] == identifier:
            return item
    raise ValueError("Transaktions-ID nicht gefunden.")
