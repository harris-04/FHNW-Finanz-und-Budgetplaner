# Verantwortlichkeit: Harris


from reports.overview import show_transactions
from transactions.transaction_core import find_transaction
from core.input_helpers import read_choice, read_id


def delete_transaction(data, identifier):
    # Entfernt eine Transaktion aus der Liste (bestehende IDs bleiben unverändert).
    item = find_transaction(data, identifier)
    data ["transactions"].remove(item)


def delete_transaction_from_menu(data):
    # Zeigt den Eintrag an und löscht ihn erst nach ausdrücklichem "JA".
    identifier = read_id("Zu löschende ID:")
    show_transactions([find_transaction(data, identifier)])
    if read_choice("Wirklich löschen? (j/n):", ("j", "n")) == "j":
        delete_transaction(data, identifier)
    else:
        print("Löschen abgebrochen.")

