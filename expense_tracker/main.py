import json
from expense import Expense

expenses = []

# 🔹 LOAD DATA
try:
    with open("data.json", "r") as f:
        data = json.load(f)

        for item in data:
            e = Expense(item["amount"], item["category"])
            expenses.append(e)
except:
    pass


# 🔹 SAVE FUNCTION
def save_data():
    data = []

    for e in expenses:
        data.append({
            "amount": e.amount,
            "category": e.category
        })

    with open("data.json", "w") as f:
        json.dump(data, f)


# 🔹 MAIN LOOP
while True:
    print("\n==== Expense Tracker ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Delete Expense")
    print("5. Filter by Category")
    print("6. Exit")

    choice = input("Enter choice: ")

    # 🔹 ADD EXPENSE
    if choice == "1":
        try:
            amt = float(input("Enter amount: "))
        except:
            print("Invalid amount")
            continue

        cat = input("Enter category: ")

        e = Expense(amt, cat)
        expenses.append(e)
        save_data()

    # 🔹 VIEW EXPENSES
    elif choice == "2":
        if not expenses:
            print("No expenses found")
        else:
            for e in expenses:
                e.display()

    # 🔹 TOTAL
    elif choice == "3":
        total = sum(e.amount for e in expenses)
        print("Total:", total)

    # 🔹 DELETE
    elif choice == "4":
        if not expenses:
            print("No expenses to delete")
            continue

        for i, e in enumerate(expenses):
            print(i, end=": ")
            e.display()

        try:
            index = int(input("Enter index to delete: "))
        except:
            print("Invalid input")
            continue

        if 0 <= index < len(expenses):
            expenses.pop(index)
            print("Deleted!")
            save_data()
        else:
            print("Invalid index")

    # 🔹 FILTER
    elif choice == "5":
        if not expenses:
            print("No expenses found")
            continue

        cat = input("Enter category: ")

        found = False
        for e in expenses:
            if e.category == cat:
                e.display()
                found = True

        if not found:
            print("No matching category found")

    # 🔹 EXIT
    elif choice == "6":
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice")