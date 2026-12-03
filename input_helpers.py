#Gemeinsame Funktionen für Benutzereingaben

from constants import CATEGORIES, INCOME_TYPE, EXPENSE_TYPE, INCOME_CATEGORY
from validation import (require_integer, parse_amount, validate_date, validate_month, validate_text)

def ask_user(prompt):
    #Erlaube bei jeder Eingabe Abbruch oder Programmende.
    value = input(prompt + " ").strip()
    if value.lower() == "/zurueck":
        raise InterruptedError("Eingabe abgebrochen.")
    if value.lower() == "/ende":
        raise EOFError
    return value

def read_value (prompt, kind):
    #Wiederhole eine Eingabe bis zur erfolgreichen Validierung."""
    while True:
        try:
            value = ask_user(prompt)
            if kind == "date":
                return validate_date(value)
            elif kind == "month":
                return validate_month(value)
            else:
                return validate_text(value)
        except ValueError as error:
            print("Ungültige Eingabe:", error)

def read_date (prompt):
    #Lese und überprüfe ein Datum.
    while True:
        try:
            value = ask_user (prompt)
            return validate_date (value)
        except ValueError as error:
            print ("Ungültige Eingabe:", error)

def read_date_range ():
    #Lese und überprüfe einen Datumszeitraum.
    while True:
        start = read_date ("Von (YYYY-MM-DD):")
        end = read_date ("Bis (YYYY-MM-DD):")
        if end >= start:
            return start, end
        print ("Enddatum darf nicht vor dem Startdatum liegen.")

def read_month (prompt):
    #Lese und überprüfe einen Monat.
    while True:
        try:
            value = ask_user (prompt)
            return validate_month (value)
        except ValueError as error:
            print ("Ungültige Eingabe:", error)

def read_text (prompt):
    #Lese und überprüfe einen Text
    while True:
        try:
            value = ask_user (prompt)
            return validate_text (value)
        except ValueError as error:
            print ("Ungültige Eingabe:", error)


def read_amount(prompt, allow_zero=False):
    #Lese einen CHF-Betrag und liefere ganze Rappen."""
    while True:
        try:
            return parse_amount(ask_user(prompt + " (CHF):"), allow_zero)
        except ValueError as error:
            print("Ungültiger Betrag:", error)


def read_id(prompt):
    #Lese eine positive ganzzahlige ID."""
    while True:
        try:
            return require_integer(int(ask_user(prompt)))
        except ValueError:
            print("Bitte eine positive ganzzahlige ID eingeben.")


def read_choice(prompt, choices):
    #Prüfe eine Auswahl anhand der sichtbaren Menüschlüssel."""
    while True:
        choice = ask_user(prompt)
        if choice in choices:
            return choice
        print("Ungültige Menüoption.")


def read_category():
    #Lese eine Ausgabenkategorie über eine nummerierte Auswahl."""
    choices = {}
    for index in range(len(CATEGORIES)):
        category = CATEGORIES[index]
        number = str(index + 1)
        choices[number] = category
        print(f"{number}. {category}")
    return choices[read_choice("Kategorie:", choices)]


def read_transaction_type():
    #Lese Einnahme oder Ausgabe."""
    choice = read_choice("1. Einnahme / 2. Ausgabe:", ("1", "2"))
    if choice == "1":
        return INCOME_TYPE
    return EXPENSE_TYPE


def read_transaction_details(kind):
    #Sammle alle Felder, bevor eine Transaktion verändert wird."""
    day = read_date("Datum (YYYY-MM-DD):")
    amount = read_amount("Betrag")
    category = INCOME_CATEGORY
    if kind == EXPENSE_TYPE:
        category = read_category()
    description = read_text("Beschreibung:")
    return {
        "type": kind,
        "date": day,
        "amount_rappen": amount,
        "category": category,
        "description": description,
    }