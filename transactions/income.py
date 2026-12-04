# Verantwortlichkeit: Ashmitha

from core.constants import INCOME_TYPE, INCOME_CATEGORY
from transactions.transaction_core import add_transaction
from core.input_helpers import read_transaction_details


def add_income(data, day, amount, description):
    # Erfasse eine Einnahme über die gemeinsame Transaktionsprüfung.
    return add_transaction(
       data, INCOME_TYPE, day, amount, INCOME_CATEGORY, description,
    )


def enter_income(data):
    # Erfasse alle Angaben und füge die geprüfte Buchung hinzu.
    fields = read_transaction_details(INCOME_TYPE)
    add_income(
        data, fields["date"], fields["amount_rappen"],
        fields["description"],
    )
