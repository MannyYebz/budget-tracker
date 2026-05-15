import argparse
from budget_tracker_mannyyebz.commands import add, list_transactions, summary, export, set_limit, chart


def main():
    parser = argparse.ArgumentParser(
        prog="budget",
        description="A personal budget tracker CLI"
    )
    subparsers = parser.add_subparsers(dest="command")
    subparsers.required = True

    # add subcommand
    add_parser = subparsers.add_parser("add", help="Add a new transaction")
    add_parser.add_argument("--amount", "-a", type=float, required=True, help="Transaction amount")
    add_parser.add_argument("--category", "-c", required=True, help="Category e.g. food, rent")
    add_parser.add_argument("--desc", "-d", required=True, help="Short description")
    add_parser.add_argument("--type", "-t", dest="type_", choices=["income", "expense"], required=True)
    add_parser.add_argument("--date", help="Date in YYYY-MM-DD format (default: today)")
    add_parser.set_defaults(func=add.run)

    # list subcommand
    list_parser = subparsers.add_parser("list", help="List transactions")
    list_parser.add_argument("--month", "-m", help="Filter by month YYYY-MM")
    list_parser.add_argument("--category", "-c", help="Filter by category")
    list_parser.add_argument("--type", "-t", dest="type_", choices=["income", "expense"])
    list_parser.add_argument("--verbose", "-v", action="store_true", help="Show extra detail")
    list_parser.set_defaults(func=list_transactions.run)

    # summary subcommand
    summary_parser = subparsers.add_parser("summary", help="Show spending summary")
    summary_parser.add_argument("--month", "-m", help="Filter by month YYYY-MM")
    summary_parser.add_argument("--verbose", "-v", action="store_true", help="Show per-transaction breakdown")
    summary_parser.set_defaults(func=summary.run)

    # export subcommand
    export_parser = subparsers.add_parser("export", help="Export transactions to CSV")
    export_parser.add_argument("--output", "-o", required=True, help="Output filename e.g. report.csv")
    export_parser.add_argument("--month", "-m", help="Filter by month YYYY-MM")
    export_parser.set_defaults(func=export.run)

    # set-limit subcommand
    limit_parser = subparsers.add_parser("set-limit", help="Set a budget limit for a category")
    limit_parser.add_argument("--category", "-c", required=True, help="Category name")
    limit_parser.add_argument("--limit", "-l", type=float, required=True, help="Spending limit")
    limit_parser.set_defaults(func=set_limit.run)

    # chart subcommand
    chart_parser = subparsers.add_parser("chart", help="Show pie chart of expenses")
    chart_parser.add_argument("--month", "-m", help="Filter by month YYYY-MM")
    chart_parser.set_defaults(func=chart.run)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()