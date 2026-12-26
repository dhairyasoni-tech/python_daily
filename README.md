# python-daily
This repo is about learning python, moving towards attaining a Good understanding of the working of the language, to obtain this skillset for pursuing a future in AI Engg.
## What's inside 
- **DAY01** - **day01_age.py**

 A simple program learning about **conditional** statements to be run on specific conditions**(generally one time)** like **if - else**, with learning user inputing of string (input()) and **integer (int(input()))**. Made a program to determine **voting by age**.

 **day01_evenodd.py** 
 
 A variation rebuild of **even odd number detection**.
- **DAY02** - **day02_guess.py** 

Built a **guessing game**, with importing **random module** and **randint** tool.
- **DAY03** - **day03_todo.py**

 Made a **to-do list planner** program using **lists** and making **functions**, Learnt to make a **Menu**.

 **day03_rebuild.py**

 Rebuilt **todo** program by memory and understanding.
- **DAY04** - **day04_contacts.py**

Made a **contactlist** program using **dictionaries {}** 

**day04_rebuild.py**

Rebuilt the code by memory, and added a variation by refining the user input by if - else , and adding a **delete contacts** function.
- **DAY05** - **day05_contacts.py**

Learnt to import **json** and saved the contacts dictionary (contactbook) into a **json file** using **json.dump()** and  made a **save contacts** function using it. **json.load()** loads the file contents back into the dictionary, or simply reads it back at startup.

**day05_rebuild.py**

Rebuilt the program by memory and added a variation to **edit contacts** in the contactbook.
- **DAY06** - **day06_expenses.py**

Made an **expense-tracker** program using **list of dictionaries**  with functions to **add expense**, **show total** of the expenses, **save expenses** and to **show expense list** . Saved the expense list in a **json** file.

**day06_rebuild.py**

Rebuilt the program by memory, added a **per item expense** function as a variation.

## How to run

Open a terminal in this folder and type `python` followed by a file name.

**Example:** `python day06_expenses.py`

**Note** - Programs from Day 5 onward create a `.json` file in the same folder to save their data.

## What I learnt

- Importing modules like `random` and `json`. Calling tools from these modules, for eg., `json.load(f)` load the contents of a file nicknamed **'f'** back into the list/dictionary like **expenses**.
- Understanding the **file mode** that we pass to `open()` (here in a **dictionary**) , like `"w"` moduled block in an `with open(...)` is used to create and file or open an existing one and wiping it off, whereas `"a"` just adds/piles up the data of lists/dictionaries into the file each time its ran. `"w"` wipes the file and writes fresh, `"a"` adds at the end, and **JSON** needs `"w"` because `"a"` would break the file.
- In a variation to add a function to edit per item expense in `day06_rebuild.py` file, Learnt that to call the small dictionaries(`expense`) one at a time from the `expenses` list , `in` only calls/grabs the **key** of the dictionary, and NOT the **values**.

- The reason that in the `if` statement, the condition is set to be `if item == expense["Item"]` rather than `if item in expense["Item"]` is that we want the exact match of the item that the user types to that of in the dictionary. Here `expense["Item"]` translates to the literal text like `"tea"`. If the user types even `"te"`, the if conditon would come out to be `True`
- A habit that has helped me is to predict the outcome before running the code, or making scratch files to understand new ideas first . My scratch files are in the `scratch` folder.

## Next 
- Learning to call APIs , SQL and a first LLM app.
