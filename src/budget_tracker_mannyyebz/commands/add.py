from datetime import date
from budget_tracker_mannyyebz import storage


def run(args):
    if args.amount <= 0:
        print("Error: --amount must be greater than 0.")
        return

    if args.date:
        try:
            date.fromisoformat(args.date)
        except ValueError:
            print("Error: --date must be in YYYY-MM-DD format.")
            return

    transaction = {
        "amount": args.amount,
        "category": args.category.lower(),
        "desc": args.desc,
        "type": args.type_,
        "date": args.date or str(date.today()),
    }
    result = storage.add_transaction(transaction)
    print(f"✅ Added [{result['id']}] {result['type']}: ${result['amount']:.2f} — {result['desc']} ({result['category']}) on {result['date']}")