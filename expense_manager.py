from models import User, Expense


class ExpenseManager:

    def add_user(self):
        print("\n===== Add User =====")
        name = input("Enter user name: ").strip()

        if name == "":
            print("Name cannot be empty.")
            return

        User.add_user(name)

    def add_expense(self):
        print("\n===== Add Expense =====")

        users = User.get_all_users()

        if len(users) == 0:
            print("No users found. Please add users first.")
            return

        description = input("Expense description: ")
        amount = float(input("Total amount: "))

        print("\nUsers:")
        for user in users:
            print(f"{user['id']}. {user['name']}")

        paid_by = int(input("Enter the User ID of the person who paid: "))

        print("\nSplit Type")
        print("1. Equal")
        print("2. Custom")

        choice = input("Choose: ")

        split_type = "Equal" if choice == "1" else "Custom"

        expense_id = Expense.add_expense(
            description,
            amount,
            paid_by,
            split_type
        )

        if split_type == "Equal":

            share = amount / len(users)

            for user in users:
                Expense.add_split(
                    expense_id,
                    user["id"],
                    share
                )

        else:

            total = 0

            for user in users:

                share = float(
                    input(f"Enter share for {user['name']}: ")
                )

                total += share

                Expense.add_split(
                    expense_id,
                    user["id"],
                    share
                )

            if round(total, 2) != round(amount, 2):
                print("\nWarning: Shares do not equal total amount.")

        print("\nExpense added successfully!")

    def view_expenses(self):

        expenses = Expense.get_expenses()

        if len(expenses) == 0:
            print("\nNo expenses available.")
            return

        print("\n========== Expense History ==========")

        for expense in expenses:

            print("-----------------------------------")
            print(f"Expense ID : {expense['id']}")
            print(f"Description: {expense['description']}")
            print(f"Amount     : ₹{expense['amount']}")
            print(f"Paid By    : {expense['paid_by']}")
            print(f"Split Type : {expense['split_type']}")
            print(f"Date       : {expense['date']}")

    def calculate_balances(self):

        users = User.get_all_users()
        expenses = Expense.get_expenses()
        splits = Expense.get_splits()

        if len(expenses) == 0:
            print("\nNo expenses available.")
            return

        balances = {}

        for user in users:
            balances[user["name"]] = 0

        expense_map = {}

        for expense in expenses:
            expense_map[expense["id"]] = expense

        for split in splits:

            expense = expense_map[split["expense_id"]]

            payer = expense["paid_by"]
            participant = split["name"]
            share = split["share"]

            if payer != participant:
                balances[payer] += share
                balances[participant] -= share

        print("\n========== Balances ==========")

        for person, balance in balances.items():

            if balance > 0:
                print(f"{person} should receive ₹{balance:.2f}")

            elif balance < 0:
                print(f"{person} owes ₹{-balance:.2f}")

            else:
                print(f"{person} is settled up.")