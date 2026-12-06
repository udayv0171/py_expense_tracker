from models import expense_model

class ExpenseServices:

    def __init__(self):
        self.expenses = []

    #Add Expense
    def add_expense(self, expense):
        self.expenses.append(expense)

    #View Expense
    def view_expense(self):

        found = False

        for expense in self.expenses:
            print("Amount:",expense.amount)
            print("Category:",expense.category)
            print("Description:",expense.description)
            print("----------------")

            found=True

            if not found:
                print("No Expenses Found")

    #Delete Expense
    def delete_expense(self, index):
        if index < 0 or index >=len(self.expenses):
            print("No Expense Found At Index:",index)
            return
        self.expenses.pop(index)
        print("Expense Delete At Index:",index)

    #Delet All Expense
    def delete_all_expense(self):
        if not self.expenses:
            print("No Expenses To Delete")
            return
        else:
            self.expenses.clear()
            print("All Expense Delete Succesfully")


    #Calculate Total
    def calculate_total_expenses(self):
        total=0
        if not self.expenses:
            print("No Expenses To Calculate")
            return total
        for expense in self.expenses:
            total +=expense.amount

        return total
        