import matplotlib.pyplot as plt
from budget_tracker_mannyyebz import storage


def run(args):
    transactions = storage.get_transactions(month=args.month, type_="expense")

    if not transactions:
        print("No expense transactions found.")
        return

    category_totals = {}
    for t in transactions:
        category = t["category"]
        category_totals[category] = category_totals.get(category, 0) + t["amount"]

    labels = list(category_totals.keys())
    sizes = list(category_totals.values())

    plt.figure(figsize=(7, 7))
    plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=140)
    plt.title("Expenses by Category")
    plt.tight_layout()
    plt.show()