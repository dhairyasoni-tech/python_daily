contacts = {}
def show_all_contacts():
    if len(contacts) == 0:
        print("No contacts in the contactbook")
    else:
        for name, number in contacts.items():
            print(name,"->",number)
def add_contact():
    name = input("Enter name ")
    number = input("Enter number ")
    contacts[name] = number
def search_contacts():
    name = input("Enter name ")
    if name in contacts:
        print(name,"->", contacts[name])
    else:
        print("Contact not found")
#Variation- To delete a contact
def delete_contact():
        name = input("Enter name to be deleted ")
        if name in contacts:
            del contacts[name]
        else:
            print("Contact not found in contactbook")
while True:
    print("Choose 1. to Show all contacts")
    print("Choose 2. to Add a contact")
    print("Choose 3. to search a contact")
    print("Choose 4. to delete a contact")
    print("Choose 5. to quit the program")
    choice = input("Enter a Choice ")
    if choice == "1":
        show_all_contacts()
    elif choice == "2":
        add_contact()
    elif choice == "3":
        search_contacts()
    elif choice == "4":
        delete_contact() 
    elif choice == "5":
        print("Byeeeee")
        break
    else:
        print("Invalid Choice")
print("The programme has ended.")

      
