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

while choice != 6:
    choice=int(input("Enter Your Choice:"))

    if choice == 1:

        amount=float(input("Enter Amount:"))
        category=str(input("Enter Category:"))
        description=str(input("Enter Description:"))

        expense = Expense(amount,category,description)

        service.add_expense(expense)
        print("Expense Added Successfully")



    if choice == 2:
        service.view_expense()



    if choice == 3:
        user_index=int(input("Enter Index To Delete Expense:"))

        service.delete_expense(user_index)



    if choice == 4:
        total = service.calculate_total_expense()

        print("Total:",total)


    if choice == 5:
        service.del_all_expense()


    if choice == 6:
        print("Exited")
        

