# Python Operators:

#1. Arithmetic Operators (Used for Mathmetical operation):
print(5+2) # Addition
print(5-2) # Subtraction
print(5*2) # Multiplication
print(10/2) # Divission
print(10%3) # Modulation
print(10//3) # Floor division
print(5**2) # Power

# 2. Assignment Operators (Storing Values)
# = (Assign): Stores a value (x = 5).
# += (Add and assign): Adds to the current value (x += 3 is the same as x = x + 3).
# -= (Subtract and assign): Subtracts from the current value (x -= 3).
# *= and /=: Multiplies or divides the current value and updates it.
# //= , %= , **=: Performs floor division, modulus, or exponentiation and updates the

num = 10
#num+= 5
num= num + 20
print(num)
x=4
x*= 5
print(x)
y= 10
z = y/2
print(z)

# 3. Comparison Operators (Comparing Values)

#  == (Equal to): Checks if two values are identical (5 == 5 is True).
# != (Not equal to): Checks if two values are different (5 != 3 is True).
#  > and <: Checks if a value is greater than or less than another (5 > 3 is True).
#  >= and <=: Checks if a value is greater than/equal to or less than/equal to another (5 >= 5 is True).

print(5 > 1 ) # true
print(5 < 1 ) # flase
print(5 >= 1) #true
print(5 <= 5) # true
print(5 == 5) #true
print(5 != 5) # false

# 4. Logical Operators (Combining Conditions)Used to combine multiple True or False conditions in decision-making.
#and: Returns True only if both statements are true (5 > 2 and 10 > 5 is True).
#or: Returns True if at least one statement is true (5 > 2 or 10 < 5 is True).
#not: Reverses the result, turning True into False (not(5 > 2) is False).

print((5 > 2) or (2 > 5))  # True
print((5 > 2) and (2 > 5))  # False

statement1 = 10>5
statement2 = 20>30
print(statement1 or statement2)
print( statement1 and statement2)
print(not (3<5))
