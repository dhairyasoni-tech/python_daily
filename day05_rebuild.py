import json
try:
    with open("contacts.json","r") as f:
        contacts = json.load(f)
except FileNotFoundError:
    contacts = {}
def save_contacts():
    with open("contacts.json","w") as f:
        json.dump(contacts, f)
def add_contacts():
    name = input("Enter a name ")
    number = input("Enter a number ")
    contacts[name] = number
    save_contacts()
def search_contact():
    name = input("Enter a name ")
    if name in contacts:
        print(name,"->",contacts[name])
    else:
        print("Contact not found in contactlist")
def show_all_contacts():
    if len(contacts) == 0:
        print("The contactlist is empty.")
    else:
        for name, number in contacts.items():
            print(name,"->",number)
def delete_contact():
    name = input("Enter name to be deleted ")
    if name in contacts:
        del contacts[name]
        save_contacts()
    else:
        print("Contact not found in contact book") 
def edit_contact(): #VARIATION
    name = input("Enter contact to be edited ")
    if name in contacts:
        number = input("Enter new number")
        contacts[name] = number
        save_contacts()
    else:
        print("Contact not in contactlist")     
while True:
    print("1. Show all Tasks")
    print("2. Add a contact")
    print("3. Search a contact")
    print("4. Delete a contact")
    print("5. Edit a contact number")
    print("6. Close the Contactlist")
    choice = input("Enter the choice ")
    if choice == "1":
        show_all_contacts()
    elif choice == "2":
        add_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        edit_contact()
    elif choice == "6":
        print("Byeeeee")
        break
    else:
        print("Invalid choice")
print("Program has ended")
        


    