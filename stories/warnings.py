#Verantwortlich: Ashmitha
#US 10 – Budgetwarnungen

WARNING_PERCENT = 80


def warning_needed(spent, limit):
    #Prüfe die Warnschwelle exakt mit ganzzahligen Rappen.
    return spent * 100 >= limit * WARNING_PERCENT


def warning_message(spent, limit):
    #Bestimme die bisherige Meldung für ein vorhandenes Budget.
    if spent > limit:
        return "Budget überschritten"
    if spent == limit:
        return "Budget vollständig erreicht"
    if warning_needed(spent, limit):
        return "Budget fast erreicht"
    return "Budget im normalen Bereich"
