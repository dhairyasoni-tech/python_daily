import sqlite3

conn = sqlite3.connect("rebuild.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTs expenses (id INTEGER PRIMARY KEY, item TEXT, amount INTEGER)") #wrote EXISTS, Found with error.

while True:
    print("1. Add an expense")
    print("2. Show all the expenses")
    print("3. Show total of all the expenses")
    print("4. Show total of a particular item")
    print("5. Delete a particular item")
    print("6. Quit")
    choice = input("Enter a choice: ")
    if choice == "1":
        item = input("Enter item: ")
        amount = int(input("Enter amount: "))
        cur.execute("INSERT INTO expenses (item,amount) VALUES (?,?)", (item,amount))#Forgot a comma, compared with previous rebuild and error
        conn.commit()
        print("Expense added to the list.")
    elif choice == "2":
        cur.execute("SELECT * FROM expenses ORDER BY amount ASC") # Forgot and Added the order sort myself after running
        rows = cur.fetchall()
        if rows == []:
            print("The expense list is empty.")
        else:
            for row in rows:
                print(row[0] ,". ", row[1], "->", row[2])
    elif choice == "3":
        total = 0
        cur.execute("SELECT * FROM expenses")
        rows = cur.fetchall()
        for row in rows:
            total += row[2]
        print("Total = ", total) #Forgot then Added total variable in this after running myself.
    elif choice == "4":
        item = input("Enter the particular item: ")
        total = 0
        cur.execute("SELECT * FROM expenses WHERE item = ?", (item,))
        rows = cur.fetchall()
        if rows == []:
            print("No such item present in the expense list.")
        else:
            for row in rows:
                total += row[2] #Wrote rows here instead of rows, caught myself by error
            print("Total of ", item, "is: ", total)
    elif choice == "5":
        item_id = int(input("Enter the particular item id: ")) #Forgot this int
        cur.execute("SELECT * FROM expenses WHERE id =?", (item_id,)) #Written idea by own
        rows = cur.fetchall()
        if rows == []:
            print("No such item id present in the expense list")
        else:
            cur.execute("DELETE FROM expenses WHERE id = ?", (item_id,))#Forgot and removed myself in error that there is no *.
            conn.commit()
            print("Item of id ", item_id, "is deleted.")
    elif choice == "6":
        print("Byeeeeeee")
        break
    else:
        print("Invalid Choice.")
conn.close()
print("Program has ended.")
