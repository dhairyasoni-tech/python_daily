# Python Notes


## Cheat Sheet

## Error Log 
1. (a)  ValueError: invalid literal for int() with base 10: 'A'
Cause: typed letters where int() expects digits.
Fix: only type digits when asked for a number.

   (b)  TypeError: can only concatenate str (not "int") to str
Cause: input() gives text, and I tried to add a number to it.
Fix: wrap input in int() to turn the text into a number. 
   
   (c)  IndentationError: expected an indented block after 'else' statement on line 7
Cause: the line under else: was not indented.
Fix: indent the line under if/else by 4 spaces (or one Tab).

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

   ## Pseudocode
   1. Even odd
      Ask for a number and convert it with int().
      Check whether it divides evenly by 2.
      If yes, print "even". Otherwise, print "odd"
    *Plan* - 1. Input number , int bahar. 
             2. If -> number % 2 ==0 , print even else odd.

