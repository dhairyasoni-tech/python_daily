import json
try:
    with open("expenses.json","r") as f:
        expenses = json.load(f)
except FileNotFoundError:
    expenses = []
#VARIATION
def per_item_expenses():
    item = input("Enter item ")
    itemTotal = 0
    for expense in expenses:
        if item == expense["Item"]:   ##NOT in expense, because in only grabs the key("Item" and "amount") not the VALUES("tea" and 20.)That's why if fails for first dictionary adn then teh second dictionanry.
            itemTotal += expense["amount"]
                      ## NO ELSE!! WARNA YE "No such item present." BAAR BAAR PRIT KAREGA WHEN IF IS FALSE.
    print(itemTotal)


def save_expenses():
    with open("expenses.json","w") as f:
        json.dump(expenses, f)
def add_expenses():
    item = input("Enter item ")
    amount = int(input("Enter amount "))
    expenses.append({"Item":item, "amount":amount})
    save_expenses()
def show_all_expenses():
    if len(expenses) == 0:
        print("No expenses yet")
    else:
        for expense in expenses:
            print(expense["Item"],"->",expense["amount"])
def show_total():
    total = 0
    for expense in expenses:
        total += expense["amount"]
    print("Total ", total)
while True:
    print("1. Show all expenses")
    print("2. Add an expense")
    print("3. Show total")
    print("4. Quit expensetracor")
    print("5. Show expense per unique item")
    choice = input("Enter a choice ")
    if choice == "1":
        show_all_expenses()
    elif choice == "2":
        add_expenses()
    elif choice == "3":
        show_total()
    elif choice == "4":
        print("Byeeeeee")
        break
    elif choice == "5":
        per_item_expenses()
    else:
        print("Invalid Choice")  
print("Program has ended")

        


