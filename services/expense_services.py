from models import expense_model

class ExpenseServices:

    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(self.expense)

    def view_expense(self):

        found = False

        for expense in self.expenses:
            print("Amount:",expense.amount)
            print("Category:",expense.category)
            print("Description:",expense.description)
            print("----------------")

            if not found:
                print("No Expenses Found")

    def delete_expense(self, index):
        if index < 0 or index >=len(self.expenses):
            print("No Expense Found At Index:",index)
            return
        self.expenses.pop(index)
        print("Expense Delete At Index:",index)

        


