name = input("What is your name? ")
age = int(input("What is your age? "))
print("Hi", name)
print("In 10 years, you will be", age + 10)
if age >= 18:
    print("You can vote.")
else:
    print("You can't vote yet.")    