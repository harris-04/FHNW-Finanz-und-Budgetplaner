# Zuständigkeit: Akshigan
# Sparziele werden unabhängig von Transaktionen geführt

from core.input_helpers import (read_amount, read_choice, read_id, read_text)
from core.validation import (format_money, require_integer, validate_text)

def add_goal (data, name, target, saved):
    #Lege ein Ziel an: Bereits Gespartes darf null sein
    name = validate_text (name)
    require_integer (target)
    require_integer(saved, 0)
    identifier = data["next_goal_id"]
    data ["savings_goals"].append({"id": identifier, "name": name, "target_rappen": target, "saved_rappen": saved})
    data ["next_goal_id"] += 1
    return identifier

def find_goal(data, identifier):
    #Suche ein Sparziel anhand seiner ID"
    require_integer (identifier)
    for goal in data ["savings_goals"]:
        if goal ["id"] == identifier:
            return goal
    raise ValueError ("Sparziel-ID nicht gefunden")

def update_saved(data, identifier, saved):
    #Aktualisiere den gesamten gesparten Betrag, keine zusätzlichen Einzahlungen

    require_integer (saved, 0)
    goal = find_goal (data, identifier)
    goal ["saved_rappen"] = saved

def goal_progress(goal):
    #Liefere Restbetrag Zielstatus und Prozenttext mit zwei Stellen"
    target = require_integer (goal ["target_rappen"])
    saved = require_integer (goal ["saved_rappen"], 0)
    # Berechne den Fortschritt ohne float auf zwei Nachkommastellen.
    percent_hundredths = (saved * 10000 + target // 2) // target
    remaining = max (0, target - saved)
    return {"remaining": remaining,
            "percent": f"{percent_hundredths // 100}.{percent_hundredths % 100:02d}%",
            "reached": saved >= target}

def show_savings_goals(data):
    #Zeige alle Sparziele mit Fortschritt und Restbetrag
    if not data ["savings_goals"]:
        print ("Kein Sparziel vorhanden.")
    for goal in data ["savings_goals"]:
        progress = goal_progress (goal)
        print (f"ID {goal['id']}: {goal ['name']}")
        print ("Ziel:", format_money (goal ["target_rappen"]))
        print ("Gespart:", format_money (goal ["saved_rappen"]))
        print ("Fortschritt:", progress ["percent"])
        print ("Fehlend:", format_money (progress ["remaining"]))
        if progress ["reached"]:
            print ("Ziel erreicht!")
        else:
            print ("Ziel noch offen.")

def manage_savings_goals(data):
    "Verwalte manuell gepflegte Sparbeträge ohne automatische Buchung."
    print ("1. Sparziel anlegen\n2. Gesparten Gesamtbetrag aktualisieren")
    print ("3. Sparziele anzeigen\n0. Zurück")
    choice = read_choice ("Auswahl:", ("0", "1", "2", "3"))
    if choice == "0":
        return
    if choice == "1":
        name = read_text ("Bezeichnung:")
        target = read_amount ("Zielbetrag")
        saved = read_amount ("Bereits gespart", allow_zero = True)
        add_goal(data, name, target, saved)
        show_savings_goals(data)
    elif choice == "2":
        show_savings_goals(data)
        identifier = read_id("Sparziel-ID:")
        saved = read_amount(
            "Neuer gesparter Gesamtbetrag",
            allow_zero=True
        )
        update_saved(data, identifier, saved)
        show_savings_goals(data)

    elif choice == "3":
        show_savings_goals(data)




