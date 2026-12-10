
from models import expense_model

class ExpenseServices:

    def __init__(self):
        self.expenses = []

    def get_size(self):

        count = 0 

        for expense in self.expenses:
            cout += 1

        return count


    def add_expense(self, expense):

        size = self.get_size()

        new_expenses = [None] * (size + 1)

        i = 0 

        while i < size:
            new_expenses[i] = self.expenses[i]
            i += 1

        new_expenses[size] = expense

        self.expenses = new_expenses


    def view_expense(self, expense):

        size = self.get_size()

        if size == 0:
            print("No Expense To View")
            return

        i = 0 

        while i < size:
            expense = self.expenses[i]

            print("Amount:,")
            print("Category:")
            print("Description:")
            print("-----------------")

            i += 1


    def calculate_total_expense(self):

        total = 0

        size = self.get_size()

        if size == 0:
            print("No Expenses To Calculate")
            return total

        i = 0

        while i < size:
            total += self.expenses[i].amount
            return total


    def del_all_expense(self):

        size = self.get_size()

        if size == 0:
            print("No Expenses To Delete")
            return

        self.expenses = []
        print("All Expenses Deleted")


    def delete_expense(self, index):

        size = self.get_size()

        if size == 0:
            print("No Expense To Delete")
            return

        new_expenses = [None] * (size - 1)

        i = 0
        j = 0

        while i < size:
            new_expenses[i] = self.expenses[i]
            j += 1

        i += 1

        self.expenses = new_expenses

        print("Expense Deleted At Index:", index)
