# Verantwortlichkeit: Ashmitha

from validation import require_integer


def warning_needed(spent, limit):
    # Prüfe, ob mindestens 80 % des Budgets verbraucht sind.
    require_integer(spent, 0)
    require_integer(limit)
    return spent * 100 >= limit * 80