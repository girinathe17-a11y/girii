print("Expense Tracker started...")
import csv
from datetime import date

FILE_NAME = "expenses.csv"

def add_expense():
    today = date.today()
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([today, category, amount])

    print("Expense added successfully ✅")

def view_total():
    total = 0
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                total += float(row[2])
        print("Total Expense:", total)
    except FileNotFoundError:
        print("No expenses found.")

while True:
    print("\n1. Add Expense")
    print("2. View Total Expense")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_total()
    elif choice == "3":
        print("Exiting program 👋")
        break
    else:
        print("Invalid choice")
