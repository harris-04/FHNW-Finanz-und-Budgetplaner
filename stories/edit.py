# Verantwortlichkeit: Ashmitha
# US 5 – Transaktionen bearbeiten

from stories.overview import show_transactions
from transaction_core import find_transaction, make_transaction
from input_helpers import read_id, read_transaction_type, read_transaction_details


def edit_transaction(data, identifier, kind, day, amount, category,
                     description):
    # Ersetze alle Angaben erst nach vollständiger Prüfung.
    old = find_transaction(data, identifier)
    replacement = make_transaction(
        identifier, kind, day, amount, category, description,
    )
    old.update(replacement)


def edit_dialog(data):
    # Zeige den alten Eintrag und erfasse seine Ersatzwerte.
    show_transactions(data["transactions"])
    identifier = read_id("Zu bearbeitende ID:")
    old = find_transaction(data, identifier)
    show_transactions([old])
    months = []
    if old["type"] == "expense":
        months.append(old["date"][:7])
    print("Bitte sämtliche neuen Werte eingeben.")
    fields = read_transaction_details(read_transaction_type())
    edit_transaction(
        data, identifier, fields["type"], fields["date"],
        fields["amount_rappen"], fields["category"], fields["description"],
    )
    new_month = fields["date"][:7]
    if fields["type"] == "expense" and new_month not in months:
        months.append(new_month)
    return months
