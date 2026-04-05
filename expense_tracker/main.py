from expense import Expense

expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Delete Expense")
    print("5. Filter by Category")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        amt = float(input("Enter amount: "))
        cat = input("Enter category: ")

        e = Expense(amt, cat)
        expenses.append(e)

    elif choice == "2":
        for e in expenses:
            e.display()

    elif choice == "3":
        total = sum(e.amount for e in expenses)
        print("Total:", total)

    elif choice == "4":
        for i, e in enumerate(expenses):
            print(i, end=": ")
            e.display()

        index = int(input("Enter index to delete: "))

        if 0 <= index < len(expenses):
            expenses.pop(index)
            print("Deleted!")
        else:
            print("Invalid index")

    elif choice == "5":
        cat = input("Enter category: ")
        for e in expenses:
            if e.category == cat:
                e.display()

    elif choice == "6":
        break