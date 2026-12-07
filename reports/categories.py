#Zuständigkeit: Akshigan

from reports.analysis import filter_transactions
from core.constants import CATEGORIES
from core.constants import EXPENSE_TYPE
from core.validation import format_money

def calculate_category_totals (items, month=None):
    # Summiere ausschliesslich Ausgaben pro Kategorie
    totals = {}
    for category in CATEGORIES:
        totals [category] = 0
    for item in filter_transactions (items, month=month, kind=EXPENSE_TYPE):
        totals[item["category"]] += item ["amount_rappen"]
    return totals

def show_categories (items):
    # Zeigt Gesamtausgaben aller Monate pro Kategorie
    print ("AUSGABEN NACH KATEGORIEN - ALLE MONATE")
    total = 0
    for category, amount in calculate_category_totals (items).items():
        print (f"{category}: {format_money(amount)}")
        total += amount
    print ("Total:", format_money(total))
    