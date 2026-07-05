import csv
import os
from datetime import datetime

FILE_NAME = "data.csv"


# -----------------------------
# Create CSV file if not exists
# -----------------------------
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])


# -----------------------------
# Add Expense
# -----------------------------
def add_expense():
    date = datetime.now().strftime("%Y-%m-%d")

    category = input("Enter Category: ").title()

    while True:
        try:
            amount = float(input("Enter Amount (₹): "))
            break
        except ValueError:
            print("❌ Please enter a valid amount.")

    description = input("Enter Description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("\n✅ Expense Added Successfully!\n")


# -----------------------------
# View Expenses
# -----------------------------
def view_expenses():

    with open(FILE_NAME, "r") as file:
        reader = list(csv.DictReader(file))

    if len(reader) == 0:
        print("\nNo expenses found.\n")
        return

    print("\n" + "=" * 70)
    print("{:<4} {:<12} {:<15} {:<10} {}".format(
        "No", "Date", "Category", "Amount", "Description"))
    print("=" * 70)

    for index, row in enumerate(reader, start=1):
        print("{:<4} {:<12} {:<15} ₹{:<9} {}".format(
            index,
            row["Date"],
            row["Category"],
            row["Amount"],
            row["Description"]
        ))

    print("=" * 70)


# -----------------------------
# Total Expense
# -----------------------------
def total_expense():

    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += float(row["Amount"])

    print(f"\n💰 Total Expense = ₹{total:.2f}\n")


# -----------------------------
# Search by Category
# -----------------------------
def search_category():

    category = input("Enter Category: ").title()

    found = False
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        print("\n")

        for row in reader:

            if row["Category"] == category:
                found = True

                print(
                    f"{row['Date']} | ₹{row['Amount']} | {row['Description']}"
                )

                total += float(row["Amount"])

    if found:
        print(f"\nTotal {category} Expense = ₹{total:.2f}\n")
    else:
        print("\nNo records found.\n")


# -----------------------------
# Delete Expense
# -----------------------------
def delete_expense():

    with open(FILE_NAME, "r") as file:
        reader = list(csv.reader(file))

    if len(reader) <= 1:
        print("\nNo expenses available.\n")
        return

    print("\nExpenses\n")

    for i in range(1, len(reader)):
        print(f"{i}. {reader[i]}")

    try:
        choice = int(input("\nEnter expense number to delete: "))

        if 1 <= choice < len(reader):

            deleted = reader.pop(choice)

            with open(FILE_NAME, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(reader)

            print("\n✅ Deleted Successfully!")
            print(deleted)

        else:
            print("Invalid Choice")

    except ValueError:
        print("Please enter a number.")


# -----------------------------
# Menu
# -----------------------------
while True:

    print("\n" + "=" * 40)
    print("💰 EXPENSE TRACKER PRO")
    print("=" * 40)
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Category")
    print("4. Total Expense")
    print("5. Delete Expense")
    print("6. Exit")

    choice = input("\nChoose Option: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        search_category()

    elif choice == "4":
        total_expense()

    elif choice == "5":
        delete_expense()

    elif choice == "6":
        print("\n👋 Thank you for using Expense Tracker!")
        break

    else:
        print("\n❌ Invalid Choice.")