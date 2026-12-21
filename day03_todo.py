#fruits = ["Mango","Apple"]
#fruits.append("Banana")
#print(fruits) 

#Now make a add to task. For any new program, ask:

#What do I need to store? (tasks → a list)
#What comes in? (the user's typing → input)
#What do I do with it? (add → append)
#What goes out? (show → print)

#tasks =  []
#task = input("Enter a task: ")
#tasks.append(task)
#print(tasks)

#Still left for Day 3:Show tasks one per line,Put "add" and "show" into functions,Add a menu so you can keep adding,Rebuild it once from memory
#fruits = ["Mango","Apple"]
#for fruit in fruits:
  #  print(fruit)

#Add this in the task prog.
#tasks = []
#task = input("Enter a task ")
#tasks.append(task)
#for task in tasks:
#    print(task)
    #functions. def - like saving a contact(function) but not calling it, INDENTATION NEEDED!!!!
#def say_hello():
#    print("Hello D")
#say_hello()
#say_hello()

tasks = []
def add_task():
    task = input("Enter a task ")
    tasks.append(task)
def show_tasks():
    for task in tasks:
        print(task)
add_task()
show_tasks()
#Challenge: write a function called add_task.It should:ask the user for a task,add it to tasks













