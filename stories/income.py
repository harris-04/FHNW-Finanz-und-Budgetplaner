# Verantwortlichkeit: Ashmitha

from transaction_core import add_transaction
from input_helpers import read_transaction_details


def add_income(data, day, amount, description):
    # Erfasse eine Einnahme über die gemeinsame Transaktionsprüfung.
    return add_transaction(
        data, "income", day, amount, "Einnahmen", description,
    )


def income_dialog(data):
    # Erfasse alle Angaben und füge die geprüfte Buchung hinzu.
    fields = read_transaction_details("income")
    add_income(
        data, fields["date"], fields["amount_rappen"],
        fields["description"],
    )
