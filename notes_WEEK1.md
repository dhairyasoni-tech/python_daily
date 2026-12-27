# Python Notes
**Day01** - Age vote conditions, Even odd variation, pushed to Gitbhub.
**Day02** - Guessing game, pushed to Github.
**Day03** - To-do list: lists, for loop on a list, functions (add_task, show_tasks). Menu + rebuild still to do.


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

3. **(a)** list
- Rule: one variable holding many items, in order.
- Syntax: `tasks = []` (empty) or `fruits = ["mango", "apple"]`
- Remember: `print(fruits)` shows the whole list with `[ ]`. `list(range(5))` builds a list from a range.

**(b)** index
- Rule: position number of an item. Counting starts at 0.
- Syntax: `fruits[0]` gives "mango".
- Remember: first item is 0, not 1.

**(c)** append
- Rule: adds one item to the END of a list.
- Syntax: `tasks.append(task)`
- Remember: `task` = one item, `tasks` = the whole list. Mixing them gives `[[...]]`.

**(d)** for loop on a list
- Rule: takes each item one at a time and runs the indented lines.
- Syntax: `for task in tasks:` then `print(task)`
- Remember: prints one item per line, unlike `print(tasks)`.

**(e)** def (function)
- Rule: saves lines under a name. It does NOT run them.
- Syntax: `def show_tasks():` then indented lines
- Remember: it's like saving a contact. Nothing happens until you call it.

**(f)** calling a function
- Rule: the name followed by `()` runs it.
- Syntax: `show_tasks()`
- Remember: no `()` means no run and no error. Define above, call below.

**(g)**  task vs tasks in a for loop
- Rule: in for task in tasks, tasks is the whole list and task is one item per round.
- Syntax: for task in tasks: print(task)
- Remember: print(tasks) prints the whole list every round. print(task) prints one item.

4. **(a)** dictionary
- Rule: stores pairs, a key and its value. I look things up by the key, not by position, like searching a name in my phone contacts.
- Syntax: contacts = {"Aman": "94563", "Riya": "95732"}
- Remember: use curly braces, a colon between key and value, and commas between pairs. Phone numbers are in quotes because they are text.
  
   **(b)** reading a value
- Rule: put the key in square brackets and I get its value back.
- Syntax: print(contacts["Aman"])
- Remember: the key must be in quotes if it is text, and it must exist or Python gives a KeyError.

   **(c)** adding and changing a pair
- Rule: one line does both. If the key is new, it adds a pair. If the key already exists, it replaces the old value.
- Syntax: contacts["Karan"] = "90000" (adds), contacts["Aman"] = "11111" (changes)
- Remember: a dictionary can't have the same key twice, so the second Aman line changes the first one.

   **(d)** len() and in with a dictionary
- Rule: len() counts the pairs. in checks if a key exists and gives True or False.
- Syntax: len(contacts) and "Riya" in contacts
- Remember: in checks the keys, not the values. Use it before reading, to avoid a KeyError.

   **(e)** .items()
- Rule: a dictionary method that gives the key and value together, one pair per round, like the whole contact card instead of only the name.
- Syntax: for name, number in contacts.items():
- Remember: the first variable gets the key and the second gets the value, whatever I call them. The brackets after items are required.

   **(f)** method
- Rule: a tool that belongs to an object and is called with a dot.
- Syntax: tasks.append(task) for lists, contacts.items() for dictionaries
- Remember: different types have different methods, so .append() works on lists but not on dictionaries.

   **(g)** list() on .items()
- Rule: .items() hands out pairs only when a loop asks, so print shows just a label. list() collects all the pairs into a normal list so I can see them.
- Syntax: print(list(contacts.items()))
- Remember: it is the same trick as print(list(range(5))). I use it only for peeking, not in the real program.

   **(h)** else has no condition
- Rule: else runs when no if or elif above it matched, so it never takes a condition. Use elif when I need one.
- Syntax: else: (right after the word, a colon)
- Remember: writing else choice == "4": gives SyntaxError: expected ':'. The fix is elif.

   **(i)** if / elif / else chain vs separate ifs
- Rule: in a chain, only the first matching branch runs. Separate ifs are all checked every time.
- Syntax: if choice == "1": ... elif choice == "2": ... else: ...
- Remember: use a chain for menus, and put else last for invalid input.

   **(j)** checking for an empty dictionary
- Rule: len() counts the pairs. If the count is 0, the dictionary is empty.
- Syntax: if len(contacts) == 0: print("No contacts")
- Remember: check this before looping, so the user sees a message and not a blank screen.

   **(k)** del
- Rule: removes a key and its value from a dictionary.
- Syntax: del contacts[name]
- Remember: the key must exist, or Python gives a KeyError. Check with in first.

5. **(a) open() aur modes**
- Rule: open() ko file ka naam aur ek mode chahiye. "w" purana sab mita ke naya likhta hai, "a" end mein add karta hai, "r" sirf padhta hai.
- Syntax: open("test.txt", "w")
- Remember: "w" aur "a" file nahi hai toh bana dete hain. "r" kabhi file nahi banata, isliye file missing ho toh error aata hai.

   **(b) with open(...) as f**
- Rule: file kholta hai, usko f naam deta hai, aur indented block khatam hote hi file apne aap band kar deta hai.
- Syntax: with open("test.txt", "r") as f:
- Remember: f ek file object hai, bilkul C++ ke objects jaisa. f.write aur f.read methods hain, jaise append aur items.

   **(c) f.write() aur f.read()**
- Rule: write file mein text daalta hai. read poori file ka text ek value mein copy kar deta hai.
- Syntax: f.write("Hello\n") aur text = f.read()
- Remember: \n se nayi line shuru hoti hai. write apne aap nayi line nahi lagata.

   **(d) import json**
- Rule: json ek toolbox hai jo dictionary ko file mein save karta hai aur wapas la deta hai.
- Syntax: import json
- Remember: bina import ke json.dump chalega nahi, NameError aayega.

   **(e) json.dump() aur json.load()**
- Rule: dump data ko file mein likhta hai. load file padh ke dictionary wapas deta hai.
- Syntax: json.dump(data, f) aur loaded = json.load(f)
- Remember: dump ke liye file "w" mode mein kholo, load ke liye "r" mode mein. f.write alag se nahi chahiye.

   **(f) try / except**
- Rule: try ke andar risky code, aur agar usme wohi error aaye jo except mein likha hai, toh except wala code chalta hai.
- Syntax: try: ... except FileNotFoundError: x = {}
- Remember: except ke saamne wohi error likhna hai jo sach mein aane waala hai. Galat naam likha toh program phir bhi crash hoga.

   **(g) del contacts[name]**
- Rule: dictionary se poori pair hata deta hai, naam aur number dono. Sirf number nahi.
- Syntax: del contacts[name]
- Remember: pehle in se check karo ki name hai ya nahi, warna KeyError aata hai.

   **(h) contacts[name] = number** (for adding contacts in **DICTIONARY**)
- Rule: yahi ek line contact ko dictionary mein sach mein store karti hai.
- Syntax: contacts[name] = number
- Remember: name aur number sirf function ke andar ke variables hain. Ye line na ho toh kuch save nahi hota.


GEMINI - **(a) open() and file modes ("w", "r", "a")**
- Rule: File ko open karta hai. `"w"` purana sab mita kar naya likhta hai, `"a"` end mein jodta hai, aur `"r"` sirf padhta hai.
- Syntax: `open("contacts.json", "w")`
- Remember: `"r"` mode nayi file khud nahi banata — file missing ho toh crash hota hai.

**(b) with open(...) as f:**
- Rule: File ko open karta hai, usko nickname `f` deta hai, aur indented block khatam hote hi file ko automatically close kar deta hai.
- Syntax: `with open("contacts.json", "r") as f:`
- Remember: `with` use karne se file close karna bhoolne ka tension nahi rehta.

**(c) import json**
- Rule: Python ka built-in JSON toolbox laata hai jo dictionaries aur lists ko file mein save aur wapas load karne deta hai.
- Syntax: `import json`
- Remember: Hamesha file ke bilkul top (line 1) par likho.

**(d) json.load(f) — Program start par**
- Rule: JSON file ko padhta hai aur uska data wapas asli Python dictionary bana kar deta hai.
- Syntax: `contacts = json.load(f)`
- Remember: Start = **R**ead (`"r"`) + **load**. Aur `contacts =` lagana mat bhoolna, warna data hawa mein ud jaayega.

**(e) json.dump(data, f) — Save karte waqt**
- Rule: Python dictionary ko JSON format mein convert karke file ke andar save kar deta hai.
- Syntax: `json.dump(contacts, f)`
- Remember: Save = **W**rite (`"w"`) + **dump**. Pehle data (`contacts`), phir file (`f`).

**(f) try / except FileNotFoundError**
- Rule: Plan A / Plan B system hai — `try` wala code chalao, aur agar file na mile toh crash hone ke bajaye `except` wala fallback chalao.
- Syntax:
  ```python
  try:
      with open("contacts.json", "r") as f:
          contacts = json.load(f)
  except FileNotFoundError:
      contacts = {}

6.  **(a) list of dictionaries**
- Rule: list har entry ko order mein rakhti hai (repeats bhi). Har entry ek chhota dictionary hai jisme uski details label ke saath hoti hain.
- Syntax: expenses.append({"item": "tea", "amount": 20})
- Remember: plain dictionary mein dusra "tea" pehle wale ko replace kar deta hai. List of dicts mein dono entries bachti hain.

   **(b) list se dictionary tak do step mein**
- Rule: pehle list se position se entry nikalo, phir dictionary se key se value.
- Syntax: expenses[0]["item"]
- Remember: expenses[0] poora dictionary deta hai. expenses[0]["item"] sirf uski value ("tea").

   **(c) for loop mein expense**
- Rule: for expense in expenses mein expense ek item hota hai, aur wo ek dictionary hai.
- Syntax: for expense in expenses: print(expense["item"], expense["amount"])
- Remember: loop ke andar expense use karo, expenses nahi. expenses poori list hai.

   **(d) total nikalna (+=)**
- Rule: pehle total = 0 loop ke bahar, phir loop mein har amount add karo.
- Syntax: total = 0 aur total += expense["amount"]
- Remember: += matlab total = total + ... ka short form. total = 0 loop ke andar rakha toh har round reset ho jaata hai.

   **(e) JSON mein list save/load**
- Rule: json list of dictionaries ko bhi waise hi save karta hai jaise dictionary ko.
- Syntax: expenses = json.load(f) aur json.dump(expenses, f)
- Remember: fallback ab expenses = [] hota hai (list), contacts wale {} se alag.

   **(f) key ka naam har jagah same rakho**
- Rule: dictionary banate waqt aur padhte waqt key bilkul same honi chahiye (capital/small bhi).
- Syntax: {"item": item, "amount": amount} aur expense["item"]
- Remember: purani saved file mein purani key rehti hai. Naam badlo toh file bhi delete karo.

   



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

3. (a)  Output `[[...]]` (no error message)
- Cause: I wrote `tasks.append(tasks)`, adding the list to itself.
- Fix: `tasks.append(task)`
   (b) "Hello D" didn't print (no error message)
- Cause: wrote `say_hello` without `()`.
- Fix: `say_hello()`

4. (a)  KeyError: 'Zoya'
- Cause: I asked for a key that is not in the dictionary.
- Fix: check first with if "Zoya" in contacts:, or add the key before reading it.

   (b) NameError: name 'Aman' is not defined
- Cause: I wrote the key without quotes, so Python thought Aman was a variable.
- Fix: put text keys in quotes, like contacts["Aman"]. This is the same mistake as q without quotes earlier.

   (c) ValueError: too many values to unpack (expected 2)**
- Cause: I wrote for name, number in contacts: without .items(), so Python tried to split a key like "Aman" into two variables.
- Fix: use contacts.items() when I want both the key and the value.

   (d) SyntaxError: expected ':'
- Cause: I wrote else choice == "4":, but else takes no condition.
- Fix: use elif choice == "4": and keep a plain else: at the end.

   (e)  KeyError when deleting a contact that doesn't exist**
- Cause: del contacts[name] on a name that is not in the dictionary.
- Fix: if name in contacts: del contacts[name] else: print("Contact not found")

5. **(a) FileNotFoundError**
- Cause: maine "r" mode mein aisi file kholi jo exist hi nahi karti.
- Fix: file ka naam aur folder check karo, pehle "w" se file bana lo, ya try/except use karo (Block 2 mein aayega).

   **(b) io.UnsupportedOperation: not writable**
- Cause: maine "r" mode mein khuli file mein f.write karne ki koshish ki.
- Fix: likhna ho toh "w" ya "a" mode mein kholo.
   
   **(c) json.decoder.JSONDecodeError**
- Cause: data.json file mein quote ya bracket toot gaya, toh JSON padhi nahi ja saki.
- Fix: file ko theek karo, ya "w" mode mein dobara dump karke naya bana do.

   **(d) TypeError: Object of type set is not JSON serializable**
- Cause: maine {"Aman","94568"} likha, comma ke saath, toh woh set ban gaya, dictionary nahi.
- Fix: key aur value ke beech colon lagao: {"Aman": "94568"}.
   GEMINI - 

   **(a) FileNotFoundError: [Errno 2] No such file or directory**
- Cause: `"r"` mode mein aisi file kholne ki koshish ki jo folder mein exist hi nahi karti.
- Fix: File ka naam/path check karo, ya `try / except FileNotFoundError:` use karo.

   **(b) io.UnsupportedOperation: not writable**
- Cause: File `"r"` (read) mode mein kholi thi aur andar `f.write()` ya `json.dump()` chala diya.
- Fix: Likhne ke liye mode ko `"w"` ya `"a"` karo.

   **(c) json.decoder.JSONDecodeError**
- Cause: JSON file khaali hai ya uska format toot gaya hai (jaise koi quote `"` ya bracket miss ho gaya).
- Fix: File ko repair karo ya delete karke program dobara run karo.

   **(d) TypeError: Object of type set is not JSON serializable**
- Cause: Dictionary banate waqt colon `:` ki jagah comma `,` lag gaya (`{"Aman", "94568"}`), jisse woh `set` ban gaya — aur JSON `set` save nahi kar sakta.
- Fix: Key aur value ke beech hamesha colon `:` lagao (`{"Aman": "94568"}`).

   **(e) NameError: name 'contacts' is not defined**
- Cause: `try:` block mein sirf `json.load(f)` likha, `contacts = json.load(f)` nahi likha. File mil gayi toh `except` skip ho gaya aur `contacts` kabhi bana hi nahi.
- Fix: Hamesha `contacts = json.load(f)` likho taaki loaded dictionary variable mein store ho.

6. **(a) TypeError: list indices must be integers or slices, not str**
- Cause: maine poori list ko word se access kiya: expenses["amount"].
- Fix: list ko position do, expenses[0]["amount"], ya loop ke andar expense["amount"] use karo.

   **(b) Total galat aaya, koi error nahi (sirf last amount)**
- Cause: total = 0 loop ke andar likha tha, toh har round reset hua.
- Fix: total = 0 loop se pehle likho.

   **(c) NameError: name 'total' is not defined**
- Cause: total = 0 likha hi nahi, aur += ko pehle se maujood value chahiye.
- Fix: loop se pehle total = 0 likho.

   **(d) TypeError: unsupported operand type(s) for +=: 'int' and 'str'**
- Cause: amount quotes mein "20" likha tha, toh woh text ban gaya.
- Fix: amount number rakho (bina quotes), ya input ko int() se convert karo.

   **(e) TypeError: unsupported operand type(s) for +=: 'int' and 'str'**
- Cause: input se amount text mein aaya aur maine usse int() mein convert nahi kiya, toh total += mein text add karne ki koshish hui.
- Fix: amount = int(input(...)) likho. Agar JSON mein pehle se text save ho gaya hai, toh expenses.json delete karke dobara chalao.

   **(f) KeyError: 'item' (key ka naam match nahi hua)**
- Cause: add karte waqt "Item" likha, dikhate waqt "item".
- Fix: dono jagah same naam rakho, aur purani JSON file delete karo.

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

3. (a) What is a list? A variable that holds many items in order. Here tasks is a list pehle empty
 What's append? Adds one item at the end.
 What's def? Define: saves the recipe, doesn't cook it. Kisis ka number save karo but call mat karo.
 How do I plan add_task? Pseudocode: store (list), in (input), do (append), out (print).
   (b) |---|---|---|
| `print(fruits)` | `['mango', 'apple']` | whole list, with `[ ]` and quotes |
| `print(fruits[0])` | `mango` | one item, no `[ ]`, no quotes |
| `print(fruits[1])` | `apple` | counting starts at 0 |
| `fruits.append("banana")` then `print(fruits)` | `['mango', 'apple', 'banana']` | goes to the END |
| `for fruit in fruits:` then `print(fruit)` | `mango` `apple` `banana` (one per line) | each item gets its own line, no `[ ]` |
| `print(list(range(5)))` | `[0, 1, 2, 3, 4]` | `list()` turns a range into a list |

**To-do list cases** (`tasks = []`, and I type `study`):

| What I wrote | Output | Why |
|---|---|---|
| `print(tasks)` before adding | `[]` | list exists but is empty |
| `task = input(...)` but NO append, then `print(tasks)` | `[]` | I got the task but never put it in the list |
| `tasks.append(task)` then `print(task)` | `study` | `task` is one item |
| `tasks.append(task)` then `print(tasks)` | `['study']` | `tasks` is the whole list |
| `tasks.append(task)` then `for task in tasks: print(task)` | `study` | loop prints one item per line |
| `tasks.append(tasks)` (WRONG) | `[[...]]` | list added into itself |
| function defined, never called | nothing | `def` only saves it |

**What happens if I remove else and type 7?**
- Rule: no branch matches, so nothing prints and the loop repeats. The user gets no feedback.
- Syntax: else: print("Invalid choice")
- Remember: always add an else to a menu.

**What if the menu print lines are above the loop?**
- Rule: the menu prints only once, so the user can't see the options on later rounds.
- Remember: lines that should repeat every round must be inside the loop.

**(x) task vs tasks in a for loop**
- Rule: in for task in tasks, tasks is the whole list and task is one item per round.
- Syntax: for task in tasks: print(task)
- Remember: print(tasks) prints the whole list every round. print(task) prints one item.

4. Dictionary - What: a dictionary stores pairs: a key and its value. Contacts on your phone: you search a name (the key) and get a number (the value).Why: a list finds things by position (tasks[0], tasks[1]), so you'd have to remember which number is Riya. A dictionary finds things by name, which is what a contact book needs.
For examople - contacts is a dictionary, with Aman and riya as keys and their number as values. Contacts = {}. SIRF ek particular key ki value ke liye print(contacts["Aman"]), toh output mein sirf Aman ka number display.
Then to add new contacts , contacts["Karan"]="59833", print(contacts). Same to change existing. print(len(contacts)) - **Len** = **Length** - Number of Keys in dictionary. print("Aman" in contacts) toh output is TRUE. Only for condition mein in use karne pe it takes out the component one by one. Idharit checks if the key is in dictionary or not.
**(a) What is the difference between a list and a dictionary?**
- Rule: a list keeps items in order and I find them by position (tasks[0]). A dictionary keeps pairs and I find them by key (contacts["Aman"]).
- Syntax: list uses [ ], dictionary uses { } with key: value.
- Remember: use a list for a simple series of items, and a dictionary when each item has a label, like a name and a number.

**(b) Why does the same line add a new contact and change an old one?**
- Rule: Python looks for the key. If it finds it, it replaces the value. If not, it creates a new pair.
- Syntax: contacts["Karan"] = "90000"
- Remember: to avoid overwriting by accident, check with in first.

Whwn loop introduced in contacts dict. , for eg - for name in contacts: print(name) , Output - Aman, Riya , Karan aisa. ONLY KEYS, NOT VALUE.
For including value - for name in contacts: print(name, contacts[name]) , Then OP mein naam ke aage number bhi aega. And ,contacts[name] is the same pattern as contacts["Aman"], but with a variable. now contacts.item() ,  make it so that you can write two variable, name and numbers both. Its a method , like as append is of list, item is of dictionaty. Now we need two pieces to make our contact book. Search peice dfor searcjhing a name  for number, than Another to add the number.

**(c) search with in, then read**
- Rule: check with in first, then read the value. It avoids a KeyError for a missing name.
- Syntax: if name in contacts: print(contacts[name]) else: print("Not found")
- Remember: in checks the keys, not the values.

**(d) a function that changes a dictionary**
- Rule: a function can add to a dictionary defined outside it, without anything special, the same way append works on a list.
- Syntax: def add_contact(): ... contacts[name] = number
- Remember: define the dictionary outside the functions, and call the functions from inside the menu loop.

**(e) Why not use a for loop to search a dictionary?**
- Rule: a dictionary finds a key directly, so in is enough. A for loop would check every pair.
- Syntax: if name in contacts: print(contacts[name])
- Remember: a for loop visits each item once and then stops. The loop that keeps going is while True.

5. **(A) "w" mode meri file ko erase kyun karta hai?**
- Rule: "w" ka matlab hai naya page shuru karo, isliye file khulte hi purana content mit jaata hai.
- Syntax: open("test.txt", "w")
- Remember: bina erase kiye add karna ho toh "a" use karo.
So with is new to me. 'f' sounds like an objects in OOPs in C++.I got to know that f.(write) we write in that something  it gets added into the file under the write or append mode block. I already knew \n. I figured that f.read() just copies what is in the file, text is a variable, and we just printed it. print(text) showed me the Hello and second line outputs as expected, and the text file is in the Python daily folder. I did the experiment. chaniging w to a just kept adding the output every time i ran it. And switching back to w just erased and started from new, giving one output. I understadn the 2nd error log that i can;'nt make changes to a file under the read only mode block, but whta's with the first eorro log exp? I mean, with open, has'nt the nothing text file been created, even though there is nothing in it.
**ANSWER - w and a hi file create karte hain!!!**

**(B) save_contacts() har change ke baad kyun, sirf end mein kyun nahi?**
- Rule: agar sirf end mein save karein aur program beech mein band ho jaaye, toh us session ka sab data chala jaata hai.
- Syntax: add ya delete ke baad turant save_contacts()
- Remember: diary roz likho, sirf raat ko nahi. Har change ke baad save karo.

**(a) load ("r") aur dump ("w") mein confuse kyun hota hai?**
- Rule: Program start hote waqt file se data andar laana hai (Read + Load). Change hone par data bahar file mein bhejna hai (Write + Dump).
- Syntax: Start → `"r"` + `json.load(f)` | Save → `"w"` + `json.dump(contacts, f)`
- Remember: **R-L** (Read-Load at start), **W-D** (Write-Dump to save).

**(b) save_contacts() har change ke baad kyun, sirf end mein kyun nahi?**
- Rule: Agar sirf quit par save karein aur beech mein laptop band ya crash ho jaaye, toh saara naya data chala jaayega.
- Syntax: `add_contacts()`, `delete_contact()`, aur `edit_contact()` ke andar change ke turant baad `save_contacts()` call karo.
- Remember: Diary har event ke baad likho, sirf raat ko sone se pehle nahi.

**(c) Why JSON and not plain text for a dictionary?**
- Rule: `f.write()` sirf plain string likh sakta hai, dictionary nahi.
- Syntax: `json.dump()` / `json.load()`
- Remember: JSON dictionary ko save karke wapas exact dictionary bana deta hai, bina extra mehnat ke.

  - What "w" does when saving contacts

   "w" opens contacts.json, wipes whatever was there, and json.dump then writes the complete current dictionary onto the blank page.

6. **(x) Expenses ke liye list of dicts kyun, plain dictionary kyun nahi?**
- Rule: ek hi item (jaise tea) kai baar aa sakta hai. Plain dictionary mein dusri entry pehli ko mita deti hai, toh total galat ho jaata.
- Syntax: [{"item": "tea", "amount": 20}, {"item": "tea", "amount": 20}]
- Remember: list entries ka order aur repeats bachati hai. Har dictionary ek entry ki details label karta hai.

**VARIATION** - 

 - You also moved contacts.json and expenses.json into the scratch folder. Nothing is broken. Your programs look for those files in the main folder, so the next time you run a program it won't find them and will start with an empty list. It then creates fresh files in the main folder. They're only practice data, so that's fine. Just don't be surprised when old contacts seem gone.

### Error log (Day 6 — Variation)

**(a) `if item in expense:` hamesha False aaya**
- Cause: Dictionary par `in` lagane se Python sirf **keys** (`"Item"`, `"amount"`) check karta hai, values (`"tea"`) nahi.
- Fix: Value compare karne ke liye `if expense["Item"] == item:` likho (capital/small letter exact match hona chahiye).

**(b) `expense["item", "amount"]` — ek bracket mein do keys**
- Cause: Ek hi dictionary lookup mein comma lagakar do keys likh di.
- Fix: Ek baar mein ek hi key nikaalo. `if` ne `"Item"` pehle hi check kar liya hai, toh `+=` mein sirf `expense["amount"]` add karo.

**(c) `else:` aur `print()` loop ke andar rakhna**
- Cause: Har bill check hote waqt `else:` chala aur `"No such item present."` har round mein print ho gaya.
- Fix: `else:` hata do aur `print(itemTotal)` ko loop ke bahar rakho, taaki final total sirf ek baar print ho (agar koi match nahi mila toh `0` print hoga).

Suppose your list has 3 bills:
[{"Item": "tea", "amount": 20}, {"Item": "bus", "amount": 15}, {"Item": "tea", "amount": 20}]

You pick up one bill (expense) at a time:

Round 1: expense is {"Item": "tea", "amount": 20}.

if checks: is expense["Item"] == "tea"? Yes.

So Python runs the indented line and grabs only expense["amount"] (20).

itemTotal becomes 0 + 20 = 20.

Round 2: expense is {"Item": "bus", "amount": 15}.

if checks: is expense["Item"] == "tea"? No.

Python skips the += line completely. itemTotal stays 20.

Round 3: expense is {"Item": "tea", "amount": 20}.

if checks: is expense["Item"] == "tea"? Yes.

Python grabs expense["amount"] (20) and adds it.  **BECUASE LIST ITEM 3 (3RD EXPENSE DICT.) MEIN SIRF EK HI AMOUNT HAI, JO HAI 20!!!**

itemTotal becomes 20 + 20 = 40.

Loop ends: Now (outside the loop) Python prints itemTotal → 40.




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
   3. make an empty list called tasks

           define add_task:
            ask the user to type a task
             add it to the end of tasks

         define show_tasks:
            for each task in tasks:
            show it on its own line

         run add_task
         run show_tasks
4. What do I store?  a dictionary of names and numbers
What are the menu options? (Add contact, Search contact, Show all, Quit.)
What does each option do? Add contact adds a new name and numer, show all contact prints all contact using the for loop for print contact.Quit breaks in the end.
Which three jobs should be functions - Add contact, search contact and ahow all contacts. 
Block 3: build the contact book (about 30 min)

Check your notebook plan first. It should say what you store, the four menu options, what each does, and which jobs become functions. If you haven't written it, take 3 minutes to do it now.

Create day04_contacts.py and build it in six small pieces, running after each:

Start: write contacts = {} at the top. It's an empty dictionary, which is the empty-list idea from tasks = [], with braces.
add_contact(): make a function from your add piece (ask name, ask number, store it). Test it by calling it twice at the bottom and printing contacts.
search_contact(): make a function from your search piece. Test it with a name you added and one you didn't.
show_contacts(): loop with .items() and print each pair. For an empty dictionary, add an if len(contacts) == 0: branch that prints "No contacts yet".
The menu loop: delete your test calls. Add while True: with the options 1. Add contact, 2. Search contact, 3. Show all, 4. Quit. Use if, elif, elif, elif and else, and call the right function in each. 4 should break.
Test the whole thing: add two contacts, search one that exists and one that doesn't, show all, type 9, and then quit.

Hints, not answers:

Define all three functions above the loop, and put only the calls inside it.
contacts sits outside the functions, like tasks did. Writing contacts[name] = number inside a function changes that same dictionary, so you don't need anything special.
The menu print lines go inside the loop, so they show every round.
Compare choices as text: "1", "2", "3", "4".

5. **(x) Contact book mein try aur with kyun chahiye?**
- Rule: pehli baar contacts.json hoti hi nahi, aur "r" mode file nahi banata, toh FileNotFoundError aata. try/except ussi pe empty dictionary de deta hai. with file ko safely band kar deta hai.
- Syntax: try: with open("contacts.json") as f: contacts = json.load(f) except FileNotFoundError: contacts = {}
- Remember: "w" se load nahi karte, woh purana data mita deta hai.
**(x) program shuru hote hi contacts load karna**
- Rule: pehle file kholne ki koshish karo (try). File hai toh json.load se purane contacts aa jaate hain. File nahi hai toh except chalta hai aur contacts = {} ban jaata hai.
- Syntax: try: with open("contacts.json", "r") as f: contacts = json.load(f) except FileNotFoundError: contacts = {}
- Remember: dono cases mein baad mein contacts exist karta hai. f.read() sirf text deta hai, json.load dictionary deta hai.
**(x) f.read() vs json.load(f)**
- Rule: f.read() poori file ka text deta hai (str). json.load(f) us text se asli dictionary bana deta hai (dict).
- Syntax: text = f.read() aur loaded = json.load(f)
- Remember: type() se check kar sakte ho. text["Aman"] chalega nahi, loaded["Aman"] chalega.

In day05_contacts.py (copied from your working Day 4 rebuild), add import json at the top and replace contacts = {} with the try / except load.
Write save_contacts(): open "contacts.json" in "w" mode and use json.dump(contacts, f).THIS SAVE CONTACTS IS SO THAT THE CONTACTS ARE PUT IN A CONTACTS FILE(Jason file or nickname f) TO BE SAVED.
Call save_contacts() at the end of add_contact() and delete_contact(), after the change.
Test:
Add two contacts, choose quit, run the file again, and choose Show all. The contacts should still be there.
Delete contacts.json from the folder and run again. It should start empty with no crash.

open("contacts.json", "w") opens (or creates) the file, and wipes the old page.
json.dump(contacts, f) writes the whole current dictionary into it.

Tidy: the add line

You were unsure whether contacts[name] = number is needed. It's the only line that actually stores the contact. name and number are variables that live only inside the function, and that line connects them to the dictionary
**I tried to build the contacts04 first from scratch..(I meant the day05, not copying the day04.) I was a bit confused for add contacts that i had to add the contacts[name] = number or not, and had to look at it to confrm. For the search all functions, i had to look up what the if conditooon demands when the contacts are empty. I forgot what syntax needed for del in delete function and had to look it up**
   (b) 1. IMPORT json

      2. LOAD contacts at startup:
   TRY:
       open "contacts.json" in "r" mode as f
       contacts = json.load(f)
   EXCEPT FileNotFoundError:
       contacts = {}

      3. DEFINE save_contacts():
   open "contacts.json" in "w" mode as f
   json.dump(contacts, f)

      4. DEFINE add_contacts():
   ask user for name and number
   contacts[name] = number
   call save_contacts()

      5. DEFINE search_contact():
   ask user for name
   IF name in contacts:
       print name -> contacts[name]
   ELSE:
       print "Contact not found"

      6. DEFINE show_all_contacts():
   IF len(contacts) == 0:
       print "Contact list is empty"
   ELSE:
       FOR name, number in contacts.items():
           print name -> number

      7. DEFINE delete_contact():
   ask user for name
   IF name in contacts:
       del contacts[name]
       call save_contacts()
   ELSE:
       print "Contact not found"

      8. DEFINE edit_contact():
   ask user for name
   IF name in contacts:
       ask user for new number
       contacts[name] = new number
       call save_contacts()
   ELSE:
       print "Contact not found"

      9. MENU LOOP (while True):
   print options 1 to 6 (Show, Add, Search, Delete, Edit, Quit)
   ask user for choice (as text: "1", "2", etc.)
   IF/ELIF call the matching function
   IF "6": print bye and BREAK
   ELSE: print "Invalid choice"

6. Plan - expense is the notebook jismein account rekhte hain. that's a list. Ismein har ek page ek dictionary ke baraber hai, jismein har ek expense likha rehta hai (tea or bus etc)

We have to build an expense tracker - Menu: 1. Add expense, 2. Show all, 3. Show total, 4. Quit.

Which three jobs become functions? - Add, show all, total 
- for adding , pehle input lo, fir .append se add karo
- for showing, if expense is empty, print no expenses yet, else for expense karke print karo expense. For loop lagate hi expense is the order selected from the expenses list. Hence, ab expense se directly item and accont likh sakhte hai, as expenses acts as an diary here.
- show total mein total for loop ke upar 0, then loop chalte hi saare amount + 0 ho jaega 
Variation upar likha hai

8. - What are we making - A github profile tracker.
   - What are we storing while the program runs? **Ans** - We are using API to call information about a users github progile, and put it in a A  LIST OF VALID USERNAMES.
   - data (dictionary) — temporary. Created by response.json() inside check_user() to hold one user's profile fields (login, bio, followers, etc.).

   history (list) — lives at the top of the file (history = []) for the whole run, storing just the valid usernames you checked (like ["dhairyasoni-tech", "octocat"]).
   - What are the 3 menu options? **Ans** - 1. Check a GitHub profile
                                            2. Show checked history
                                            3. Quit
   - 200 means that username is found, 404  no username found, and anything else, then we just print the status code at the end
   






