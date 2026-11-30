print("Willkommen beim FHNW Finanz- und Budgetplaner!")

import sys
from pathlib import Path

from menu import start_application
from stories.storage import DEFAULT_PATH


def main(path=DEFAULT_PATH):
    """Starte Laden, Menü und geordnetes Beenden."""
    return start_application(path)


def command_line():
    """Lese den optionalen Speicherpfad mit einfachen Bedingungen."""
    arguments = sys.argv[1:]
    if arguments == []:
        return main()
    if arguments == ["--help"] or arguments == ["-h"]:
        print("Start: python3 main.py [--data DATEI]")
        print("Ohne --data: data/finance_data.json im Projektordner.")
        return 0
    if len(arguments) == 2 and arguments[0] == "--data":
        return main(Path(arguments[1]))
    print("Ungültiger Aufruf. Verwende: python3 main.py [--data DATEI]")
    return 2


if __name__ == "__main__":
    raise SystemExit(command_line())

