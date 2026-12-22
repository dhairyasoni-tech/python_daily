tasks = []
def add_task():
    task = input("Enter a task")
    tasks.append(task)
def show_tasks():
    for task in tasks:
        print(task)
while True:
    print("Enter 1 to add a task")
    print("Enter 2 to show tasks")
    print("Enter 3 to Quit Program")
    choice = input("Choose- ")
    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        print("Bye")
        break
    else:
        print("Invalid choice")
print("Program has ended.")
