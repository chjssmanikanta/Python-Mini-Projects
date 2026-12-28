import json
import os

FILE_NAME = "expenses.json"


# Load expenses from file
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


# Save expenses to file
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# Add a new expense
def add_expense():
    expenses = load_expenses()

    category = input("Enter expense category: ")
    amount = float(input("Enter expense amount: "))
    description = input("Enter description: ")

    expense = {
        "category": category,
        "amount": amount,
        "description": description
    }

    expenses.append(expense)

    save_expenses(expenses)

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found!")
        return

    print("\n===== ALL EXPENSES =====")

    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. Category: {expense['category']}")
        print(f"   Amount: Rs.{expense['amount']}")
        print(f"   Description: {expense['description']}")


# Calculate total expenses
def total_expenses():
    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    print(f"\nTotal Expenses: Rs.{total}")


# Search expenses by category
def search_expense():
    expenses = load_expenses()

    category = input("Enter category to search: ").lower()

    found = False

    for expense in expenses:
        if expense["category"].lower() == category:
            print(expense)
            found = True

    if not found:
        print("No expenses found in this category!")


# Delete an expense
def delete_expense():
    expenses = load_expenses()

    view_expenses()

    if not expenses:
        return

    try:
        choice = int(input("Enter expense number to delete: "))

        if 1 <= choice <= len(expenses):
            deleted = expenses.pop(choice - 1)
            save_expenses(expenses)
            print(f"Deleted expense: {deleted['category']}")
        else:
            print("Invalid expense number!")

    except ValueError:
        print("Please enter a valid number!")


# Main application
def main():

    while True:

        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Search by Category")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            search_expense()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()