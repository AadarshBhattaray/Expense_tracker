import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "expenses.json"

def load_expenses():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)
