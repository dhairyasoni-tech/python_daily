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

#**DAY05 FILE SAVINGS AND EDITING**
#**Block 1 - New Ideas, open() with modes w(write) , a(append), and r(read); while open() as f; and f.write(text)
#with open("test.txt","w") as f:  #Change w to a and run twice - Output mein jitni baar run, utni baar Hello and second line add. Run it once - two times in putput(one add). twice - three times as one more add. In text file, 3 baar likha hua hai.
#    f.write("Hello\n")           #Change back to w and when we run, file mein sirf ek baar likha hua hai, kyuki a - append  = add karta hai , w - write = poora file eraase karke shuru se start karta hai
#    f.write("Second line\n")
#with open("test.txt","r") as f:
#    text = f.read()
#print(text)
#ERRORS-    
#Break it on purpose (log each error: cause and fix)
#1. Try to read a file that does'nt exist
#with open("nothing.txt","r") as f:
#    print(f.read())
#FileNotFoundError: [Errno 2] No such file or directory: 'nothing.txt'
    
#2. Try to write inside a read mode block
#with open("test.txt","r") as f:
#    f.write("oops")
    #io.UnsupportedOperation: not writable

#**DAY05 - JSON**
#Step 1 - json.dump put the data in the file data.json or simply nicknamed as f. Its done under the w block
#import json
#data = {"Aman":"94576","Riya":"87569"}
#with open("data.json", "w") as f:
#    json.dump(data,f)
#Step 2
#with open("data.json","r") as f:
#    loaded = json.load(f)
#print(loaded)
#print(type(loaded))
#print(loaded["Aman"])

#IDEA 2 - TRY AND EXCEPT
#import json
#missing = {"Aman":"94568"}
#with open("missing.json","w") as f:
#    json.dump(missing,f)
#try:
#    with open("missing.json","r") as f:
#        x = json.load(f)
#except FileNotFoundError: #1. Change filenotfounderror to keyerror. - FileNotFoundError: [Errno 2] No such file or directory: 'missing.json'.
#                              # Hence, except ke saamne wohi error jo aane waala hai
#    x = {}
#print(x)                    
#2 If Directly missing = {"Aman","94568"}, then also same output, as r cannot create files itslef    

#Understand json.load(f)
#import json
#data = {"Aman":"94576","Riya":"87569"}
#with open("data.json","r") as f:
#    text = f.read()
#print(text)
#print(type(text))
#with open("data.json","r") as f:
#    loaded = json.load(f)
#print(loaded)
#print(type(loaded)) 
#The double quotes are the file's own characters, and the single quotes are how Python displays a dictionary. They look alike, but only loaded can be used as loaded["Aman"].

#UNDERSTADING `in` 
#print("te" in "tea")
#print("te" == "tea" )
#expense = {"Item":"tea", "amount":20}
#print("Item" in expense)

#Warmup    
#names = ["tea","bus","chai"] 
#print(names[0])
#print(names[2])
#print(len(names))
#print(list(range(3)))