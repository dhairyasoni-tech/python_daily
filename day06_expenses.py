#expenses = []
#expenses.append({"Iteam":"Tea","amount":20})
#total = 0
#for expense in expenses:
#    total += expense["amount"]
#print(total)

import json #Block 3
try:
    with open("expenses.json","r") as f:
        expenses = json.load(f)
except FileNotFoundError:
    expenses = []  
def save_expenses():
    with open("expenses.json","w") as f:
        json.dump(expenses, f)
 #block 2
def add_expense():
    item = input("Enter item ")
    amount = int(input("Enter amount "))
    expenses.append({"Item":item,"amount":amount})
    save_expenses()
def show_expenses():
    if len(expenses) == 0:
        print("No expenses yet")
    else:
        for expense in expenses:
            print(expense["Item"],"->", expense["amount"])
def show_total():
    total = 0
    for expense in expenses:
        total += expense["amount"]
    print("Total = ", total)
while True:
    print("1. Show expenses")
    print("2. Add expenses")
    print("3. Show total")
    print("4. Quit Tracker")
    choice = input("Enter choice ")
    if choice == "1":
        show_expenses()
    elif choice == "2":
        add_expense()
    elif choice == "3":
        show_total()
    elif choice == "4":
        print("Byeeee")
        break
    else:
        print("Invalid option")
print("Program ended.")
    


    