#**DAY 02 BLOCK 1**

#import random 
#secret = random.randint(1, 10)
#print(secret, secret, secret)

#print(list(range(5)))
#print(list(range(2,8)))
#print(list(range(0,10,2)))
#print(list(range(5,0,-1)))

#for i in range(5):
#    print("Round ",i)
#print("After the loop, i is ",i)

#print("a" in "cat")
#print("m" in "cat")

#Error checking - NameError- name 'random' is not defined. Did you forget to import 'random'?
#import random as r
#secret = random.randint(1, 10)
#print(secret)
#for fix - random.randint to r.randint
#import random as r; secret = r.randint(1, 10); print(secret)

#Error Checking

#**DAY 03 BLOCK 3 - MENU**
#while True:
#    name  = input("Enter your Name ")
#    print("Hi ", name)
#It will ask infintie times as the condition is always true.

#while True:
#    word = input("Type something (q to quit) ")
#    if word == "q":
#        break
#    print("You typed ", word)
#print("Bye")

#Printing a Menu

#while True:
 #  print("2. Say Bye")
  #  print("3. Quit")
   # choice = input("Choose ")
    #if choice == "1":
   #     print("Hello!")
    #elif choice == "2":
     #   print("Bye!")
   # elif choice == "3":
   #     break
   # else:
   #     print("Invalid Choice")
#print("Program Ended")

#**DAY04** SCRATCH DICTIONARY

#contacts = {"Aman":"94563","Riya":"95732"}
#print(contacts)
#print(contacts["Aman"])
#contacts["Karan"] = "90000"
#print(contacts)
#contacts["Aman"] = "11111"
#print(contacts)
#print(len(contacts))
#print("Riya" in contacts)
#print("Zoya" in contacts)

#**DAY04 BLOCK2**
#looping over a dictionary


#contacts = {"Aman": "94563", "Riya": "95732", "Karan": "90000"}
#for name in contacts:
#    print(name)

#contacts =  {"Aman": "94563", "Riya": "95732", "Karan": "90000"}
#for name in contacts:
#    print(name, contacts[name])

#contacts = {"Aman": "94563", "Riya": "95732", "Karan": "90000"}
#for number, name in contacts.items():
#    print(name,"->",number) 
#print(list(contacts.items()))

#SEARCH PEICE
#contacts = {"Aman": "94563", "Riya": "95732", "Karan": "90000"}
#name = input("Search a name ")
#if name in contacts:
#  print(name,"->", contacts[name])
#else:
#  print("Name not found")

#ADD PEICE
#contacts = {"Aman": "94563", "Riya": "95732", "Karan": "90000"}
#name = input("Enter name ")
#number = input("Enter number ")
#contacts[name] = number
#print(contacts)

# LEARN del 
#contacts =  {"Aman": "94563", "Riya": "95732", "Karan": "90000"}
#name = input("Enter name to be deleted ")
#del contacts[name]
#for name, number in contacts.items():
#    print(name,"->", number)
