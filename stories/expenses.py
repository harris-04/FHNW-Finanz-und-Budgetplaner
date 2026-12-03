"US 2 - Ausgaben erfassen: Zuständigkeit: Akshigan"

from transaction_core import add_transaction
from input_helpers import read_transaction_details
from constants import EXPENSE_TYPE

def add_expense (data, day, amount, category, description):
    "Erfasse eine Ausgabe über die gemeinsame Transaktionsprüfung"
    return add_transaction (data, "expense", day, amount, category, description)

def expense_dialog (data):
    "Erfasse alle Angaben und füge die geprüfte Buchung hinzu"
    fields = read_transaction_details (EXPENSE_TYPE)
    add_expense (data, fields ["date"], fields ["amount_rappen"], fields ["category"], fields ["description"])

    return [fields ["date"] [:7]]