from budget_tracker_mannyyebz import storage


def run(args):
    transactions = storage.get_transactions(
        month=args.month,
        category=args.category,
        type_=args.type_,
    )

    if not transactions:
        print("No transactions found.")
        return

    if args.verbose:
        # Full detailed table
        print(f"\n{'ID':<5} {'Date':<12} {'Type':<10} {'Category':<12} {'Amount':>10} {'Description'}")
        print("-" * 65)
        for t in transactions:
            print(f"{t['id']:<5} {t['date']:<12} {t['type']:<10} {t['category']:<12} ${t['amount']:>9.2f} {t['desc']}")
        print("-" * 65)
    else:
        # Compact version
        print(f"\n{'ID':<5} {'Category':<12} {'Type':<10} {'Amount':>10}")
        print("-" * 40)
        for t in transactions:
            print(f"{t['id']:<5} {t['category']:<12} {t['type']:<10} ${t['amount']:>9.2f}")
        print("-" * 40)

    print(f"Total transactions: {len(transactions)}")