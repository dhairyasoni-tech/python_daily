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
    name = input("Enter name ")
    number = input("Enter number ")
    contacts[name] = number
    save_contacts()
def search_contact():
    name = input("Enter name ")
    if name in contacts:
        print(name,"->",contacts[name])
    else:
        print("Contact not Found")
def show_all_contacts():
    if len(contacts) == 0:
        print("No contacts in contactbook")
    else:
        for name, number in contacts.items():
            print(name,"->", number)
def delete_contact():
    name = input("Enter name to be deleted ")
    if name in contacts:
        del contacts[name]
    else:
        print("Contact not found in contactbook")
    save_contacts()
while True:
    print("1. Show all contacts")
    print("2. Add a contact")
    print("3. Search for a contact")
    print("4. Delete a contact")
    print("5. Quit the program")
    choice = input("Choose ")
    if choice == "1":
        show_all_contacts()
    elif choice == "2":
        add_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Byeeee")
        break
    else:
        print("Invalid Choice")
print("Program has ended")


       



    