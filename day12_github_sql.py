import sqlite3
import requests
conn = sqlite3.connect("github.db")
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS profiles (id INTEGER PRIMARY KEY, login TEXT UNIQUE, name TEXT, bio TEXT, location TEXT)")
def check_profile(): #Big - Hence make a function
    username = input("Enter Github username: ").strip() # Edge case (someone renamed their account from "oldname" to "newname"): If no one uses 
                        #old name, github goes to page with login as newname. Hence, we use lower with login because of this specific case.
    if username == "":
        print("You did not enter a valid github username.")
        return      #Exits to the menu - No else needed. 
    url = "https://api.github.com/users/" + username
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            login = data.get("login", username).lower() #Better to put lowercase on (Important for choice 3) 
            name = data.get("name") or "Not set" #If left side of or is "" or None, it prints the right side directy
            bio = data.get("bio") or "Not set"
            location = data.get("location") or "Not set"
            print("Login: ", login)
            print("Name: ", name)
            print("Bio: ", bio)
            print("Location: ", location)
            try: 
                cur.execute("INSERT INTO profiles (login, name, bio, location) VALUES (?,?,?,?)", (login, name, bio, location))
                conn.commit()
                print("Saved new profile")
            except sqlite3.IntegrityError: #if the login is duplicate - working like an else in if elese statement
                cur.execute("UPDATE profiles SET name=?, bio=?, location=? WHERE login = ?", (name, bio, location, login))#Used FROM instead of SET
                conn.commit() #Because if lorvalds updated his bio, then if login matches, it wil completely skip on updating other things
                print("Updated existing profile.")   
        elif response.status_code == 404:
            print("User not found")    
        else:
            print("Error: ", response.status_code)
    except requests.exceptions.Timeout:
        print("The request took too long.")
    except requests.exceptions.ConnectionError:
        print("Check your URL/Internet connection again.")
    except requests.exceptions.RequestException as e:
        print("Network error: ", e)
while True:
    print("1. Check a Github profile")
    print("2. Show saved profiles/profile history")
    print("3. Delete a particular profile by their login")
    print("4. Clear all profiles in profiles history/Saved profiles")
    print("5. Quit")
    choice = input("Enter choice ")
    if choice == "1":
        check_profile()
    elif choice == "2":
        cur.execute("SELECT * FROM profiles")
        rows = cur.fetchall()
        if rows == []:
            print("No saved profiles yet")
        else:
            for row in rows:
                print("ID->", row[0],"\nLogin->", row[1],"\nName->", row[2],"\nBio->", row[3],"\nLocation->", row[4])
    elif choice == "3":
        login = input("Enter Github login username: ").strip().lower()
        if login == "":
            print("Invalid login username")
        else:
            cur.execute("DELETE FROM profiles WHERE login = ?", (login,))
            conn.commit()
            if cur.rowcount == 0: #Counts how many rows deleted
                print("Login username not present/saved in profile history") 
            else:
                print("Profile deleted.")              
    elif choice == "4":
        confirm = input("Are you REALLY REALLY REALLY REALLY sure you want to clear ALL profiles????? (y/n): ").strip().lower()
        if confirm == "y":
            cur.execute("DELETE FROM profiles") # No where here.
            conn.commit()
            print("All the saved profiles are deleted.")
        elif confirm == "n":
            print("Alright bro/sis, your profiles are untouched.")
        else:
            print("BROTHER/SISTER what are you typing?!! Invalid choice")
        
    elif choice == "5":
        print("Byeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee")
        break
    else:
        print("Invalid Choice")
conn.close()
print("Program Ended")
        
