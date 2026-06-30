import sqlite3

class ExpenseTracker:
    def __init__(self):
        self.conn = sqlite3.connect("expenses.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            unit_price REAL NOT NULL,
            total_price REAL NOT NULL
        )
        """)
        self.conn.commit()

    def add_expenses(self):
        item_name = input("Enter item name: ")
        quantity = int(input("Enter item quantity: "))
        unit_price = float(input("Enter item price: "))

        total_price = quantity * unit_price

        self.cursor.execute("""
        INSERT INTO expenses(item_name, quantity, unit_price, total_price)
        VALUES (?, ?, ?, ?)
        """, (item_name, quantity, unit_price, total_price))

        self.conn.commit()
        print("Expense added successfully!")

    def view_expenses(self):
        self.cursor.execute("SELECT * FROM expenses")
        records = self.cursor.fetchall()

        if not records:
            print("No expenses found.")
            return

        print("\n--- Expense List ---")
        for row in records:
            print(
                f"ID: {row[0]} | "
                f"Item: {row[1]} | "
                f"Quantity: {row[2]} | "
                f"Unit Price: {row[3]} | "
                f"Total Price: {row[4]}"
            )

    def update_expenses(self):
        expense_id = int(input("Enter expense ID to update: "))

        self.cursor.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,))
        record = self.cursor.fetchone()

        if not record:
            print("Expense not found.")
            return

        item_name = input("Enter new item name: ")
        quantity = int(input("Enter new quantity: "))
        unit_price = float(input("Enter new unit price: "))
        total_price = quantity * unit_price

        self.cursor.execute("""
        UPDATE expenses
        SET item_name = ?, quantity = ?, unit_price = ?, total_price = ?
        WHERE id = ?
        """, (item_name, quantity, unit_price, total_price, expense_id))

        self.conn.commit()
        print("Expense updated successfully!")

    def delete_expenses(self):
        expense_id = int(input("Enter expense ID to delete: "))

        self.cursor.execute("SELECT * FROM expenses WHERE id = ?", (expense_id,))
        record = self.cursor.fetchone()

        if not record:
            print("Expense not found.")
            return

        self.cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        self.conn.commit()
        print("Expense deleted successfully!")

    def calculate_expenses(self):
        self.cursor.execute("SELECT SUM(total_price) FROM expenses")
        total = self.cursor.fetchone()[0]

        if total is None:
            total = 0

        print(f"Total Expenses = {total}")

    def close(self):
        self.conn.close()


# Main program
tracker = ExpenseTracker()

while True:
    print("\n1. Add Expenses")
    print("2. View Expenses")
    print("3. Update Expenses")
    print("4. Delete Expenses")
    print("5. Calculate Total Expenses")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        tracker.add_expenses()
    elif choice == "2":
        tracker.view_expenses()
    elif choice == "3":
        tracker.update_expenses()
    elif choice == "4":
        tracker.delete_expenses()
    elif choice == "5":
        tracker.calculate_expenses()
    elif choice == "6":
        tracker.close()
       # print("Program closed.")
        break
    else:
        print("Invalid choice.")