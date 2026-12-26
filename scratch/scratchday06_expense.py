#DAY06 LIST OF DICT.

expenses = []
expenses.append({"item":"tea", "amount":20})
expenses.append({"item":"bus", "amount":15})
expenses.append({"item":"tea", "amount":20})
print(expenses)
print(len(expenses))
print(expenses[0])
                                           #print(expenses["amount"]) not applicable as pehle list dekhkta hai
print(expenses[0]["item"])
print(expenses[1]["amount"])
for expense in expenses:
    print(expense["item"] ,"->", expense["amount"]) #expense is the chosen order from the list, in every expense is a dictionary

#WHEREAS PLAIN DICT.

#spent = {}
#spent["bus"] = 15
#spent["tea"] = 20
#print(spent)
#print(len(spent))

#NOW TOTAL OF LIST OF DICT. AMT.
total = 0
for expense in expenses:
    total += expense["amount"]  #total = total + expense["amount"]
print("Total ", total)
