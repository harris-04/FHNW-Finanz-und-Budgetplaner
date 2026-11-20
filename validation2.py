"""Gemeinsame Prüfungen und exakte Betragsformatierung."""

from datetime import date
#tedtttttttt

CATEGORIES = (
    "Essen", "Kleidung", "Freizeit", "Transport", "Wohnen",
    "Gesundheit", "Sonstiges",
)


def require_integer(value, minimum=1):
    """
    Prüfe ganze Zahlen; bool ist trotz int-Verwandtschaft ungültig.
    """
    if type(value) is not int or value < minimum:
        raise ValueError(f"Ganze Zahl ab {minimum} erforderlich.")
    return value


def parse_amount(text, allow_zero=False):
    """Wandle CHF-Text ohne Rundung in ganze Rappen um."""
    text = text.strip().replace(",", ".")
    parts = text.split(".")
    if len(parts) > 2 or not parts[0]:
        raise ValueError("Betrag wie 45.90 eingeben.")
    for part in parts:
        if not part:
            raise ValueError("Nur Ziffern und ein Dezimaltrenner erlaubt.")
        for character in part:
            if character not in "0123456789":
                raise ValueError(
                    "Nur Ziffern und ein Dezimaltrenner erlaubt.",
                )
    fraction = "00"
    if len(parts) == 2:
        if len(parts[1]) > 2:
            raise ValueError("Höchstens zwei Nachkommastellen erlaubt.")
        fraction = parts[1]
        if len(fraction) == 1:
            fraction += "0"
    amount = int(parts[0]) * 100 + int(fraction)
    minimum = 1
    if allow_zero:
        minimum = 0
    return require_integer(amount, minimum)


def format_money(amount):
    """Zeige auch negative Salden in Rappen und CHF an."""
    if type(amount) is not int:
        raise ValueError("Der Betrag muss in ganzen Rappen vorliegen.")
    sign = ""
    if amount < 0:
        sign = "-"
    absolute = abs(amount)
    rappen = f"{absolute:,}".replace(",", "'")
    francs = f"{absolute // 100:,}".replace(",", "'")
    return f"{sign}{rappen} Rp. (CHF {sign}{francs}.{absolute % 100:02d})"


def validate_date(value):
    """Akzeptiere ausschliesslich echte Kalenderdaten in YYYY-MM-DD."""
    if not isinstance(value, str):
        raise ValueError("Datum als YYYY-MM-DD eingeben.")
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        raise ValueError("Ungültiges Datum; erwartet wird YYYY-MM-DD.")
    if parsed.isoformat() != value:
        raise ValueError("Datum als YYYY-MM-DD eingeben.")
    return value


def validate_month(value):
    """Prüfe Jahr und Monat einschliesslich der führenden Nullen."""
    if not isinstance(value, str) or len(value) != 7:
        raise ValueError("Monat als YYYY-MM eingeben.")
    validate_date(value + "-01")
    return value


def validate_text(value):
    """Verlange sichtbaren, einzeiligen Text ohne Steuerzeichen."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Text darf nicht leer sein.")
    if not value.isprintable():
        raise ValueError("Bitte einzeiligen Text ohne Steuerzeichen nutzen.")
    return value.strip()


def validate_type(value):
    """Prüfe die beiden erlaubten Transaktionstypen."""
    if value not in ("income", "expense"):
        raise ValueError("Typ muss income oder expense sein.")
    return value


def validate_category(value):
    """Prüfe eine Ausgabenkategorie aus der festen Auswahl."""
    if value not in CATEGORIES:
        raise ValueError("Ungültige Ausgabenkategorie.")
    return value


def ask(prompt):
    """Erlaube bei jeder Eingabe Abbruch oder Programmende."""
    value = input(prompt + " ").strip()
    if value.lower() == "/zurueck":
        raise InterruptedError("Eingabe abgebrochen.")
    if value.lower() == "/ende":
        raise EOFError
    return value


def read_value(prompt, kind):
    """Wiederhole eine Eingabe bis zur erfolgreichen Validierung."""
    while True:
        try:
            value = ask(prompt)
            if kind == "date":
                return validate_date(value)
            elif kind == "month":
                return validate_month(value)
            else:
                return validate_text(value)
        except ValueError as error:
            print("Ungültige Eingabe:", error)


def read_amount(prompt, allow_zero=False):
    """Lese einen CHF-Betrag und liefere ganze Rappen."""
    while True:
        try:
            return parse_amount(ask(prompt + " (CHF):"), allow_zero)
        except ValueError as error:
            print("Ungültiger Betrag:", error)


def read_id(prompt):
    """Lese eine positive ganzzahlige ID."""
    while True:
        try:
            return require_integer(int(ask(prompt)))
        except ValueError:
            print("Bitte eine positive ganzzahlige ID eingeben.")


def read_choice(prompt, choices):
    """Prüfe eine Auswahl anhand der sichtbaren Menüschlüssel."""
    while True:
        choice = ask(prompt)
        if choice in choices:
            return choice
        print("Ungültige Menüoption.")


def read_category():
    """Lese eine Ausgabenkategorie über eine nummerierte Auswahl."""
    choices = {}
    for index in range(len(CATEGORIES)):
        category = CATEGORIES[index]
        number = str(index + 1)
        choices[number] = category
        print(f"{number}. {category}")
    return choices[read_choice("Kategorie:", choices)]


def read_kind():
    """Lese Einnahme oder Ausgabe."""
    choice = read_choice("1. Einnahme / 2. Ausgabe:", ("1", "2"))
    if choice == "1":
        return "income"
    return "expense"


def read_transaction(kind):
    """Sammle alle Felder, bevor eine Transaktion verändert wird."""
    day = read_value("Datum (YYYY-MM-DD):", "date")
    amount = read_amount("Betrag")
    category = "Einnahmen"
    if kind == "expense":
        category = read_category()
    description = read_value("Beschreibung:", "text")
    return {
        "type": kind,
        "date": day,
        "amount_rappen": amount,
        "category": category,
        "description": description,
    }
