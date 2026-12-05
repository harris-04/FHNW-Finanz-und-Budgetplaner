# Verantwortlichkeit: Harris

# Lädt und speichert überprüfte Finanzdaten als JSON.

import json
from pathlib import Path

from transactions.transaction_core import create_transaction
from core.validation import require_integer, validate_month, validate_text


PROJECT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_PATH = PROJECT_DIR / "data" / "finance_data.json"


def create_empty_data():
    # Erstellt eine neue, leere Datenstruktur.
    return {
        "transactions": [], "budgets": {}, "savings_goals": [],
        "next_transaction_id": 1, "next_goal_id": 1
    }


def check_data_fields(value, expected):
    # Kontrolliert, ob das Dictionary genau die richtigen Schlüssel hat.
    if not isinstance(value, dict):
        raise ValueError("Ungültige Datenstruktur oder unbekannte Felder")
    if len(value) != len(expected):
        raise ValueError("Ungültige Datenstruktur oder unbekannte Felder")
    for key in expected:
        if key not in value:
            raise ValueError("Ungültige Datenstruktur oder unbekannte Felder")


def validate_ids(ids, next_id):
    # Stellt sicher, dass jede ID gültig und einzigartig ist.
    require_integer(next_id)
    seen = []
    for identifier in ids:
        if identifier in seen or identifier >= next_id:
            raise ValueError("Doppelte IDs oder ungültiger ID-Zähler")
        seen.append(identifier)


def validate_data(data):
    # Prüft die Struktur und Werte der gespeicherten Finanzdaten --> ob alle gespeicherten Finanzdaten gültig sind.
    # Also, ob Liste; Dic.
    check_data_fields(data, create_empty_data())
    for name in ("transactions", "savings_goals"):
        if not isinstance(data[name], list):
            raise ValueError(f"{name} muss eine Liste sein.")
    if not isinstance(data["budgets"], dict):
        raise ValueError("budgets muss ein Dictionary sein.")
    ids = []
    for item in data["transactions"]:
        check_data_fields(item, (
            "id", "type", "date", "amount_rappen", "category", "description",
        ))
        create_transaction(
            item["id"], item["type"], item["date"], item["amount_rappen"], item["category"], item["description"]
        )
        ids.append(item["id"])
    validate_ids(ids, data["next_transaction_id"])
    ids = []
    for goal in data["savings_goals"]:
        check_data_fields(goal, ("id", "name", "target_rappen", "saved_rappen"))
        require_integer(goal["id"])
        validate_text(goal["name"])
        require_integer(goal["target_rappen"])
        require_integer(goal["saved_rappen"], 0)
        ids.append(goal["id"])
    validate_ids(ids, data["next_goal_id"])
    for month, amount in data["budgets"].items():
        validate_month(month)
        require_integer(amount)
    return data


def load_data(path=DEFAULT_PATH):
    # Lädt die Daten aus der JSON-Datei (gibt leere Daten zurück, falls die Datei fehlt)
    path = Path(path)
    try:
        with open(path, "r", encoding="utf-8") as stream:
            data = json.load(stream)
    except FileNotFoundError:
        return create_empty_data()
    except(ValueError, UnicodeError, RecursionError) as error:
        raise ValueError(f"Die Datei konnte nicht gelesen werden: {error}") from error
    return validate_data(data)


def save_data(data, path=DEFAULT_PATH):
    # Ersetzt die bisherige Datei erst, wenn die neuen Daten komplett geschrieben sind.
    validate_data(data)
    path = Path(path)
    # Auch eine nach dem Start beschädigte Datei nicht überschreiben.
    load_data(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    number = 0
    # Vorhandene Reste erhalten und einen freien Namen verwenden.
    while True:
        try:
            stream = open(temporary, "x", encoding="utf-8")
            break
        except FileExistsError:
            number += 1
            temporary = path.with_name(path.name + f".{number}.tmp")
    try:
        with stream:
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        # Erst jetzt ist die neue Datei vollständig geschrieben.
        temporary.replace(path)
    finally:
        if temporary.exists():
            temporary.unlink()







