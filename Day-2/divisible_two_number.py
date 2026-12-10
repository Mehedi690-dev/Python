# Take two integers a and b as input. Find and print the number between 1 to 1000 that is divisible by both numbers.
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
print(f"Numbers between 1 and 1000 that are divisible by both {a} and {b}:")
for i in range(1, 1001):
    if i % a == 0 and i % b == 0:
        print(i)