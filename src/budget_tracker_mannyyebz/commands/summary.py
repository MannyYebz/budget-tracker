from budget_tracker_mannyyebz import storage


def run(args):
    transactions = storage.get_transactions(month=args.month)
    limits = storage.get_limits()

    if not transactions:
        print("No transactions found.")
        return

    total_income = sum(t["amount"] for t in transactions if t["type"] == "income")
    total_expenses = sum(t["amount"] for t in transactions if t["type"] == "expense")
    net = total_income - total_expenses

    category_totals = {}
    for t in transactions:
        if t["type"] == "expense":
            category = t["category"]
            category_totals[category] = category_totals.get(category, 0) + t["amount"]

    print("\n" + "=" * 40)
    print("       BUDGET SUMMARY")
    print("=" * 40)
    print(f"  Total Income:    ${total_income:>10.2f}")
    print(f"  Total Expenses:  ${total_expenses:>10.2f}")
    print(f"  Net Balance:     ${net:>10.2f}")
    print("=" * 40)
    print("\n  Spending by Category:")
    print("-" * 40)
    for category, total in category_totals.items():
        limit = limits.get(category)
        warning = ""
        if limit and total > limit:
            warning = f"  ⚠️  OVER LIMIT (limit: ${limit:.2f})"
        print(f"  {category:<15} ${total:>8.2f}{warning}")
    print("-" * 40)