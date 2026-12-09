#A conditional statement in Python lets your program make decisions
# and run different blocks of code depending on
# whether a condition evaluates to True or False.
# Python handles decision-making using the if, elif, and else keywords,
# along with strict indentation.
marks = 78
if (marks >= 80):
    print("Grade: A+")
elif marks >= 70:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
else:
    print("Grade: Fail")

#
#The Core Conditional Keywords:

# if: Tests the first condition and runs its code block only if the condition is True.

#elif (Else If): Tests a new condition if all previous if and elif
# conditions were False (you can use as many elif blocks as needed).
#else: Acts as a final fallback and runs its code block when every
# condition above it is False (it takes no condition).


# Advanced Conditional Patterns:
#Nested if Statements: You can place an if statement inside another if statement
#to check secondary conditions after the first one passes.
age = 20
has_nid = True

if age >= 18:
    if has_nid:
        print("You can vote.")
    else:
        print("You need an NID card first.")


#Combining Conditions with Logical Operators:
#You can check multiple rules on a single line using and, or, and not.

temperature = 28
is_sunny = True

if temperature > 25 and is_sunny:
    print("Great weather for a walk!")

#Ternary Operator (One-Line if-else):
#For simple decisions, you can write an if-else statement on a single line.
age = 16
status = "Adult" if age >= 18 else "Minor"
print(status)

#The pass Statement: If you want to create an empty if block temporarily
# without getting an error, put pass inside it.
x = 10
if x > 5:
    pass




