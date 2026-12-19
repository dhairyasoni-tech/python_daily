name = input("What is your name? ")
age = int(input("What's your age? "))
print("Hi", name)
print("After 10 years, your age would be ", age + 10)
if age>= 18:
    print("You can vote.")
else:
    print("You can't vote yet.")