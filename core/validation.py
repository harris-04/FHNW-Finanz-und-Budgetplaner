#Zuständigkeit: Harris, Ashmitha, Akshigan
#Gemeinsame Prüfungen und exakte Betragsformatierung.

from datetime import date
from core.constants import CATEGORIES, INCOME_TYPE, EXPENSE_TYPE

def require_integer(value, minimum=1):
    #Prüfe ganze Zahlen; bool ist trotz int-Verwandtschaft ungültig.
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
    try:
        validate_date(value + "-01")
    except ValueError:
        raise ValueError("Ungültiger Monat; erwartet wird YYYY-MM.")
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
    if value not in (INCOME_TYPE, EXPENSE_TYPE):
        raise ValueError("Typ muss income oder expense sein.")
    return value


def validate_category(value):
    """Prüfe eine Ausgabenkategorie aus der festen Auswahl."""
    if value not in CATEGORIES:
        raise ValueError("Ungültige Ausgabenkategorie.")
    return value