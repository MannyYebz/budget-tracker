import csv
from budget_tracker_mannyyebz import storage


def run(args):
    if not args.output.endswith(".csv"):
        print("Error: --output filename must end in .csv")
        return

    transactions = storage.get_transactions(month=args.month)

    if not transactions:
        print("No transactions found.")
        return

    with open(args.output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "date", "type", "category", "amount", "desc"])
        writer.writeheader()
        writer.writerows(transactions)

    print(f"✅ Exported {len(transactions)} transactions to '{args.output}'")