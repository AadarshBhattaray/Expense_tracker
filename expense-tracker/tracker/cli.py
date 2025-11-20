from .service import add, get_all, delete, update, summary

def run_cli():
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Update expense")
        print("4. Delete expense")
        print("5. Summary")
        print("6. Exit")

        choice = input("Choose: ")

        if choice == "1":
            amount = float(input("Amount: "))
            category = input("Category: ")
            description = input("Description: ")
            exp = add(amount, category, description)
            print("Added:", exp)

        elif choice == "2":
            for e in get_all():
                print(e)

        elif choice == "3":
            exp_id = int(input("ID: "))
            amount = input("Amount (blank to skip): ")
            category = input("Category (blank to skip): ")
            description = input("Description (blank to skip): ")
            update(exp_id, float(amount) if amount else None,
                   category or None, description or None)
            print("Updated.")

        elif choice == "4":
            exp_id = int(input("ID: "))
            delete(exp_id)
            print("Deleted.")

        elif choice == "5":
            total, categories = summary()
            print("Total =", total)
            print("By category:")
            for c, val in categories.items():
                print(c, ":", val)

        elif choice == "6":
            break

        else:
            print("Invalid choice")
