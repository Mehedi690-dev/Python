# Nested loop example
for row in range(1, 3):
    for col in range(1, 3):
        print(f"Row {row}, Col {col}")

# Using enumerate() for index and value
colors = ["Red", "Green", "Blue"]
for index, color in enumerate(colors):
    print(index, color)

# Using else with a loop
for n in range(3):
    print(n)
else:
    print("Loop completed without break.")
