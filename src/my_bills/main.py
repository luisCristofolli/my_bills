"""Exemplo mínimo de CLI para gerenciar contas."""

from pathlib import Path
import json

def list_bills(folder: Path) -> dict:
    """Lista arquivos de contas em uma pasta"""
    bill_files = list(folder.glob("*.txt"))
    return {"count": len(bill_files), "files": [str(f) for f in bill_files]}

def main():
    folder = Path("./bills")
    folder.mkdir(exist_ok=True)
    result = list_bills(folder)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
