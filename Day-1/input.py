# Input allows a user to enter information while a program is running.
# Python uses the input () function.

name = input("Enter your name: ")
print("Hello,", name , "How are you")
#The message inside input() tells the user what to enter.

age = input("Enter your age: ")
print("You are", age, "years old.")
# The value returned by input()
# normally a string, even if the user enters a number.

age = int(input("Enter your age: "))
next_age = age + 1
print("Next year, you will be", next_age)

price = float(input("Enter the price: "))
quantity = int(input("Enter the quantity: "))
total = price * quantity
print("Total amount:", total)