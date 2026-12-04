#US 2 - Ausgaben erfassen: Zuständigkeit: Akshigan

from transactions.transaction_core import add_transaction
from core.input_helpers import read_transaction_details
from core.constants import EXPENSE_TYPE

def add_expense(data, day, amount, category, description):
    # Erfasse eine Ausgabe über die gemeinsame Transaktionsprüfung
    return add_transaction(data, EXPENSE_TYPE, day, amount, category, description)

def enter_expense(data):
    # Erfasse alle Angaben und füge die geprüfte Buchung hinzu
    fields = read_transaction_details (EXPENSE_TYPE)
    add_expense(data, fields ["date"], fields ["amount_rappen"], fields ["category"], fields ["description"])

    return [fields ["date"] [:7]]