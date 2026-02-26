expenses = []

def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    expenses.append({"amount": amount, "category": category})
    print("Expense added successfully!\n")

def view_expenses():
    if not expenses:
        print("No expenses recorded.\n")
        return
    
    print("\nAll Expenses:")
    for i, expense in enumerate(expenses, 1):
        print(f"{i}. {expense['category']} - {expense['amount']}")
    print()

def total_expense():
    total = sum(expense["amount"] for expense in expenses)
    print(f"\nTotal Spending: {total}\n")

def category_summary():
    summary = {}
    for expense in expenses:
        summary[expense["category"]] = summary.get(expense["category"], 0) + expense["amount"]
    
    print("\nCategory Summary:")
    for category, amount in summary.items():
        print(f"{category} : {amount}")
    print()

while True:
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Spending")
    print("4. Category Summary")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        category_summary()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.\n")
