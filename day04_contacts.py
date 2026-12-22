contacts = {}
def add_contact():
    name = input("Enter name ")
    number = input("Enter number")
    contacts[name] = number
#add_contact()
#add_contact()
#print(contacts)
def show_all_contacts():
    if len(contacts) == 0:
        print("No contacts in contactbook")
    else:
        for name, number in contacts.items():
            print(name,"->", number)
    
def search_name():
    name = input("Enter name ")  #HE DOES'NT KNOW THE NUMBER THAT'S WHY INPUT ONLY NAME
    if name in contacts:
        print(name,"->",contacts[name])
    else:
        print("Contact not Found")
while True:
    print("1. Show all contacts")
    print("2. Add a contact")
    print("3. Search a contact")
    print("4. Quit")
    choice = input("Choose ")
    if choice == "1":
        show_all_contacts()
    elif choice == "2":
        add_contact()
    elif choice == "3":
        search_name()
    elif choice == "4":
        print("Bye")
        break
    else:
        print("Invalid Choice")
print("Program has ended")

