from services.expense_services import ExpenseServices
from models.expense_model import Expense

service= ExpenseServices()

def show_menu():
    print("----EXPENSE TRACKER----")
    print("1.Add Expense:")
    print("2.View Expense:")
    print("3.Delete Expense:")
    print("4.Calculate Total Expense:")
    print("5.Delete All Expenses:")
    print("6.Exit")

choice=0

show_menu()

while choice !=6:
    choice=int(input("Enter You Choice:"))


    if choice == 1:
        amount = int(input("Enter Amount: "))
        category = input("Enter Category: ")
        description = input("Enter Description: ")

        exp = Expense(amount, category, description)
        
        service.add_expense(exp)
        print("Expense Added Successfully!")
        
    elif choice == 2:
        print("Your Expenses")
        service.view_expense()
    elif choice == 3:
        user_index=int(input("Enter Index To Delete Expense:"))
        service.delete_expense(user_index)
        print("Expense Deleted Successfully At Index:",user_index)
    elif choice ==4:
        total = service.calculate_total_expenses()
        print("Total:",total)
    elif choice == 5:
        service.delete_all_expense()
    elif choice == 6:
        print("Exited")