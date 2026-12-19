# import random
#secret = random.radint(1, 10)
#print(secret)

#count = 1
#while count <= 5:
 #   print("Count is ", count)
 #   count = count + 1
  
#for i in range(5):
 #   print("Round", i)






import random
secret = random.randint(1 ,10)
guess = 0
while guess != secret:
    guess = int(input("Enter your number "))
    if guess == secret:
        print("Correct")
    elif guess > secret:
        print("Lower")
    else:
        print("Higher")
    
    


    