# Type Conversion: Type Conversion is the general process of changing
# a value from one data type to another (such as converting an integer into a decimal)

num_a = 10.4
num_b = 25
sum = num_a + num_b
print(sum)
print("Data Type:", type(sum))

# Type Casting:Type Casting specifically refers to doing this
# manually using built-in functions.
num_a = 10.4
num_b = 25
sum = int(num_a) + num_b
print(sum)
print("Data Type:", type(sum))

#Common Type Casting Functions:
#int(): Converts a compatible value into a whole number.
#float(): Converts a value into a decimal number.
#str(): Converts any data type into text (String).
#list(), tuple(), set(): Converts between different collection types.


#find method
name = "Tony Strack"
print( name)
print(name.find("T"))
print(name. replace("TonyStrack" , "Mehedi Hasan"))

# check method
print('T' in name)
print('S' in name)

# Key words: False, None, True, and, as, assert, async,
# await, break, class, continue, def, del, elif, else, except
# , finally, for, from, global, if, import, in, is, lambda, nonlocal,
# not, or, pass, raise, return, try, while, with, yield