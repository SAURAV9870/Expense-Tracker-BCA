import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "amount", "description"]


def prepare_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def add_expense():
    expense_date = input("Date (YYYY-MM-DD, blank for today): ").strip()
    if not expense_date:
        expense_date = date.today().isoformat()

    category = input("Category: ").strip()
    description = input("Description: ").strip()

    try:
        amount = float(input("Amount: Rs. "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow({
            "date": expense_date,
            "category": category or "Other",
            "amount": f"{amount:.2f}",
            "description": description
        })

    print("Expense saved successfully.")


def read_expenses():
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def view_expenses():
    records = read_expenses()

    if not records:
        print("No expenses recorded yet.")
        return

    print("\nDATE            CATEGORY     AMOUNT       DESCRIPTION")
    print("-" * 65)

    for item in records:
        print(
            f"{item['date']:<12} {item['category']:<14} "
            f"Rs. {float(item['amount']):>8.2f}   "
            f"{item['description']}"
        )


def show_summary():
    records = read_expenses()
    total = sum(float(item["amount"]) for item in records)
    by_category = {}

    for item in records:
        category = item["category"]
        amount = float(item["amount"])
        by_category[category] = by_category.get(category, 0) + amount

    print(f"\nTotal expenses: Rs. {total:.2f}")

    if by_category:
        print("Category-wise spending:")
        for category, amount in sorted(by_category.items()):
            print(f"{category}: Rs. {amount:.2f}")
    else:
        print("No data available for summary.")


def main():
    prepare_file()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Expense Summary")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            print("Thank you for using Expense Tracker.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
