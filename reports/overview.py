#US 3 - Transaktionen anzeigen: Geplante Zuständigkeit: Akshigan

from core.validation import format_money
from core.constants import INCOME_TYPE


def transaction_lines (items):
    #Erfasse lesbare Zeilen in Erfassungsreihenfolge
    lines = []
    for item in items:
        if item ["type"] == INCOME_TYPE:
            kind = "Einnahme"
        else:
            kind = "Ausgabe"
        lines.append (f"ID{item['id']} | {item ['date']} | {kind} | "
                      f"{format_money (item ['amount_rappen'])} | " 
                      f"{item['category']} | {item ['description']}")

    if not lines:
        lines.append ("Keine Transaktionen gefunden.")
    return lines

def show_transactions (items):
    "Gib alle Zeilen oder eine Meldung bei leerem Ergebnis aus."
    for line in transaction_lines (items):
        print (line)