# Python Notes
**Day01** - Age vote conditions, Even odd variation, pushed to Gitbhub.
**Day02** - Guessing game, pushed to Github.


## Cheat Sheet
1. **(a)** for loop
- Rule: repeats the indented lines once for each value. The colon and the indentation are required.
- Syntax: `for i in range(5):`
- Remember: `i` is just a name that Python fills in each round. I can name it anything.

**(b)** while loop
- Rule: repeats the indented lines while the condition is true. The colon and the indentation are required.
- Syntax: `while count <= 5:`
- Remember: something inside must change the condition, or it never stops. Ctrl+C stops it.**KEEP REPEATING UNTIL RIGHT**

**(c)** Signs
- Rule: `=` puts a value in a variable. `==` checks if two things are equal. `!=` checks if they are not equal.
- Syntax: `age = 20`, then `if age == 20:`, then `if age != 20:`. `>=` means greater or equal.
- Remember: `=` and `==` are different things, and mixing them up is a common mistake

**(d)** in
- Rule: in a for loop, `in` means "take items one at a time from this". Outside a loop, it checks if something is inside something else and gives True or False.
- Syntax: `for letter in "cat":` and `"a" in "cat"`
- Remember: in `for i in range(5)`, `in` takes each number from range(5) and puts it into i.

**(i)** as
- Rule: `as` gives a nickname to something I import.
- Syntax: `import random as r`, then `r.randint(1, 10)`
- Remember: after using `as`, only the nickname works. `random.randint` would give a NameError.

2. **(a)** import
- Rule: brings in a ready-made toolbox (a module). I must import it before using it.
- Syntax: `import random`
- Remember: without it, Python gives a NameError. Never name my own file random.py.

**(b)** random.randint
- Rule: picks one random whole number, like a lucky draw. Both ends can be picked.
- Syntax: `random.randint(1, 10)`
- Remember: every call picks a new number. Store it once with `secret = random.randint(1, 10)`.

**(c)** range
- Rule: makes a series of numbers. It starts at 0 unless I say otherwise and stops before the last number.
- Syntax: `range(5)` is 0 to 4. `range(2, 8)` is 2 to 7. `range(0, 10, 2)` is 0, 2, 4, 6, 8.
- Remember: to see the numbers, use `print(list(range(5)))`.


## Error Log 
1. (a)  ValueError: invalid literal for int() with base 10: 'A'
- Cause: typed letters where int() expects digits.
- Fix: only type digits when asked for a number.

   (b)  TypeError: can only concatenate str (not "int") to str
- Cause: input() gives text, and I tried to add a number to it.
- Fix: wrap input in int() to turn the text into a number. 
   
   (c)  IndentationError: expected an indented block after 'else' statement on line 7
-Cause: the line under else: was not indented.
-Fix: indent the line under if/else by 4 spaces (or one Tab).

2. (a) NameError: name 'random' is not defined
- Cause: I used random without import random.
- Fix: add `import random` at the top of the file.

   (b) Loop that never stops (no error message)
- Cause: nothing inside the while loop changes the condition.
- Fix: press Ctrl+C, then add a line inside the loop that changes the variable.

   (c)  "Correct" printed every round (no error message)
- Cause: print("Correct") was indented (written below print in else conditon , or under the else line itself.), so it sat inside the while loop.
- Fix: press Shift+Tab to move it back in line with while. Lines after the loop must not be indented.
   

## Questions to ask/Hints - 
1. What happens when I not give int to age code ?
   age = int(input("What is your age? "))

   input always gives back text.
   Hence if I write 20, its read as text "20" not number 20 and "20" + 10 is error.
   "20" + "10" gives 2010.
   20 + 10 gives me 30.
   "20" + 10 gives me error.

   The 'int' outside the input converts "20" to 20.
   Thus , when age = A to produce error, int tries to convert "A" to a number, but cannot, as A is not a number. int() works on text made of digits only, like "20".

   Indetation - In if else statement , (a) colon(:) not semicolon(;) after if conditon and else. And the every line in if/else (below it, like print in this case) should both be indented(Same spaced - Usaually tab or 4 spaced) with each other. Error tells AFTER which line(7) and condition(else) the indentation is needed.

2. **import** - basically to call any modyle in py. Modules sab ek saath rakhne par clutter and confusion. 
   **Random** is basically a toolbox which contains tools like **randint** (random-int). import calls this.
   **random.randint(1, 10)** ismein random - yaha se tool nikalana hai toh uske liye dot(.), then (1,10) are limits with 1 and 10 INCLUDED.
   Toh ye 1-10 mein se ek random number nikaal ke dega - randint function.
   **range()** basically number ko count karne ke liye aur daalne ke liye, so that I don't have to type 0,1,2... by hand to input these values.
   LEKIN the number you enter is not in the limit. for eg rang(5) mein count is 0 to 4.
   Sirf range ke numbers ko print karne ke liye **list** use karte hain. ki print(list(range(5))) then it displays.
   **for i in range(5):**
   **print("Round", i)** Isko saaghna hai,
   for ke baad i likne se py automatically knows i as varaible, in matalab kisi mein se one at a time value uthana in order, toh wo range(5) hai, uske 0 to 4 mein se 0 uthaega aur aage loop mein round 0 print ho jaega. 
   Where it goes next: **for** doesn't only work with range. It goes through anything that has items, and the variable takes each item in turn:
   **for letter in "AI":**
   **print(letter)**
    That prints A, then I.
    **from random import randint** pulls only randint into  program, so you call it directly as randint(1, 10), with no random.
    **import random as r** is the same as **import random**, but you give the module a short nickname, so you write r.randint(1, 10). This is very common with longer module names, and you'll see import numpy as np and import pandas as pd all the time in AI code.
    **secret** is actually storing this random number form the random.randint(1,10) waale code mein. This is a number guessing game. Agar IRL mein khele, ki Kannu ne ek number socha random 1 - 10 mein se, then he wrote in paper , so that it remains constant. Av mein 2-3 baar galat guess karunga , toh jo uska original guess tha, wo toh same rahega. (Written on paper = Stored in secret)
    But if we don't store in secret, than the number will be random every time we guess it. mere ek galat guess karne mein kannu koi doosra random number le lega. 
    **in**(a) in for loop - puts something in something 1 at a time
          (b) in kahin aur, jaise - print("a" in "cat")    # True
                                    print("z" in "cat")    # False
              check karne ke liye if something IS in something.



## Pseudocode
   1. Even odd
      Ask for a number and convert it with int().
      Check whether it divides evenly by 2.
      If yes, print "even". Otherwise, print "odd"
    *Plan* - 1. Input number , int bahar. 
             2. If -> number % 2 ==0 , print even else odd.
   2. Guessing game
      block 1 - computer picks a random number (stored in secret)
      We have to give input , then it will compare the input with the secret variable number. If its low, print lower, and higer if high.
      We have to keep repeating unless we guess the number. BUT **the secret value should remain the same.** correct guess - print correct.
    *Plan* - 1. Random number, then we input it.
           - 2. If, elif , else conditon - for higher, lower or correct guess
           - 3. Make a loop so it keeps asking for guess until its correct. (While)
      Variation - attempt limit - he guess limit

         Right now, a player can guess forever. The variation gives them only 5 tries. If they use all 5 without winning, the game ends and tells them the secret number.
         **PLAN** - Before the loop, make a variable attempts and set it to 0.
         Each time the player guesses, add 1 to attempts.
         The loop should stop when either the guess is right or attempts reaches 5.
         After the loop, check what happened: if guess == secret, print a win message with how many tries it took. Otherwise print "Game over" and show the secret.

