class Expense:
    def __init__(self, amount, category):
        self.amount = amount
        self.category = category

    def display(self):
        print(f"Amount: {self.amount} | Category: {self.category}")