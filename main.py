from database import create_tables
from expense_manager import ExpenseManager


def main():
    create_tables()

    manager = ExpenseManager()

    while True:
        print("\n===== Google Pay Expense Sharing =====")
        print("1. Add User")
        print("2. Add Expense")
        print("3. View Expenses")
        print("4. Calculate Balances")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            manager.add_user()

        elif choice == "2":
            manager.add_expense()

        elif choice == "3":
            manager.view_expenses()

        elif choice == "4":
            manager.calculate_balances()

        elif choice == "5":
            print("\nThank you for using the Expense Sharing App!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()