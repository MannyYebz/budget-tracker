import json
import os
from datetime import date

# Build path to data/transactions.json relative to this file
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, "data")
DATA_FILE = os.path.join(DATA_DIR, "transactions.json")

DEFAULT_DATA = {"meta": {"next_id": 1}, "transactions": [], "limits": {}}


def ensure_data_file():
    """Create data directory and transactions.json if they don't exist."""
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_DATA, f, indent=2)


def load_data() -> dict:
    ensure_data_file()
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data: dict) -> None:
    """Write the full data store to disk."""
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def get_all_transactions() -> list[dict]:
    return load_data()["transactions"]


def add_transaction(transaction: dict) -> dict:
    """Append a transaction and return it with its assigned id."""
    data = load_data()
    transaction["id"] = data["meta"]["next_id"]
    data["meta"]["next_id"] += 1
    data["transactions"].append(transaction)
    save_data(data)
    return transaction


def get_transactions(month=None, category=None, type_=None):
    """Return transactions, optionally filtered."""
    transactions = get_all_transactions()

    if month:
        transactions = [t for t in transactions if t["date"].startswith(month)]
    if category:
        transactions = [t for t in transactions if t["category"] == category.lower()]
    if type_:
        transactions = [t for t in transactions if t["type"] == type_]

    return transactions


def set_limit(category: str, limit: float) -> None:
    data = load_data()
    data["limits"][category.lower()] = limit
    save_data(data)


def get_limits() -> dict:
    return load_data()["limits"]