"""Exemplo mínimo de CLI para gerenciar contas."""

from pathlib import Path
import json
import csv




def list_bills(folder: Path) -> dict:
    """Lista arquivos de contas em uma pasta"""
    bill_files = list(folder.glob("*.txt"))
    return {"count": len(bill_files), "files": [str(f) for f in bill_files]}

def initial_program():

    month = []


    date = str(input("Enter your month: : "))
    month.append(date)

    is_running = True
    total_bills = 0

    while is_running:
        bill = str(input("Enter with name de bill: : "))
        value = float(input("Enter your value the bill: : "))

        options = str(input("Do you want to add another bill? (y/n): ")).lower()

        if options != "y":
            total_bills += value
            break

    print(f"Total bills: {total_bills}")



def main():
    folder = Path("./bills")
    folder.mkdir(exist_ok=True)
    result = list_bills(folder)
    initial_program()
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
