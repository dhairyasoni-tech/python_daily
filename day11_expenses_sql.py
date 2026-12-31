import sqlite3
#Forgot means I looked into the scratch File
conn = sqlite3.connect("expenses.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, item TEXT, amount INTEGER)") #Forgot  to write "TABLE"

while True:
    print("1. Add an expense")
    print("2. Show all expenses")
    print("3. Show Total of  all the expenses")
    print("4. Show Total a particular expense")
    print("5. Quit")
    choice = input("Enter a choice ")
    if choice == "1":
        item = input("Enter item: ")
        amount = int(input("Enter amount: "))
        cur.execute("INSERT INTO expenses (item, amount) VALUES (?,?)", (item, amount)) #Forgot the syntax -> INTO, VALUES , expenses ()
        conn.commit()
    elif choice == "2":
        cur.execute("SELECT * FROM expenses")
        rows = cur.fetchall()
        if rows == []:  #Did'nt know this, seen from the given instructions , also did'nt know the order but understood the order.
            print("No expenses yet.")
        for row in rows:
            print(row[0],". ", row[1], "->", row[2]) #To make it a little neater
    elif choice == "3":
        cur.execute("SELECT * FROM expenses")
        rows = cur.fetchall()
        total = 0
        for row in rows:
            total += row[2]
        print("Total of all Expenses: ", total)
    elif choice == "4":
        item = input("Enter the particular item: ")
        cur.execute("SELECT * FROM expenses WHERE item = ?", (item,))
        total = 0
        rows = cur.fetchall()
        if rows == []:
            print("This item is not present in the expense-list.")
        else:
            
        #No need to write code  written below as SQL select already did that. - Correction after submission.
       # found = False
       # for row in rows:
       #     if item == row[1]:
            total += row[2]
       #         found = True
       # if found == False:
       #     print("The item is not in the expense list.")
            print("Total for ",item ,"is: ", total)
    elif choice == "5":
        print("Byeeeeeeeeeeeeee")
        break
    else:
        print("Invalid Choice")
conn.close()
print("Program ended. ")

    







