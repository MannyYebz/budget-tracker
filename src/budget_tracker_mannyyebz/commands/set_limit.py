from budget_tracker_mannyyebz import storage


def run(args):
    if args.limit <= 0:
        print("Error: --limit must be greater than 0.")
        return

    storage.set_limit(args.category, args.limit)
    print(f"✅ Budget limit for '{args.category}' set to ${args.limit:.2f}")