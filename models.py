from database import get_connection


class User:
    @staticmethod
    def add_user(name):
        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users (name) VALUES (?)",
                (name,)
            )
            conn.commit()
            print(f"User '{name}' added successfully!")

        except Exception:
            print("User already exists!")

        finally:
            conn.close()

    @staticmethod
    def get_all_users():
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()

        conn.close()
        return users


class Expense:
    @staticmethod
    def add_expense(description, amount, paid_by, split_type):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO expenses (description, amount, paid_by, split_type)
            VALUES (?, ?, ?, ?)
        """, (description, amount, paid_by, split_type))

        expense_id = cursor.lastrowid

        conn.commit()
        conn.close()

        return expense_id

    @staticmethod
    def add_split(expense_id, user_id, share):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO expense_splits (expense_id, user_id, share)
            VALUES (?, ?, ?)
        """, (expense_id, user_id, share))

        conn.commit()
        conn.close()

    @staticmethod
    def get_expenses():
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                expenses.id,
                expenses.description,
                expenses.amount,
                users.name AS paid_by,
                expenses.split_type,
                expenses.date
            FROM expenses
            JOIN users
            ON expenses.paid_by = users.id
            ORDER BY expenses.date DESC
        """)

        expenses = cursor.fetchall()

        conn.close()
        return expenses

    @staticmethod
    def get_splits():
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                expense_splits.expense_id,
                users.name,
                expense_splits.share
            FROM expense_splits
            JOIN users
            ON expense_splits.user_id = users.id
        """)

        splits = cursor.fetchall()

        conn.close()
        return splits