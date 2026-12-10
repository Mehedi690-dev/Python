# Syntax Structure for a while loop:
# initialization                               # 1. Start with a counter variable
# while condition:                              # 2. Check if the condition is True
#     # code to execute                         # 3. Indented body (4 spaces)
#     update_step                              # 4. Update the variable to stop eventually

counter = 1  # 1. Start with a counter variable
while counter <= 5:  # 2. Check if the condition is True
    print("Counter:", counter)  # 3. Indented body (4 spaces)
    counter += 1  # 4. Update the variable to stop eventually


#syntax Structure for a for loop:
#for item in sequence:   # 1. Loop variable + 'in' + iterable sequence
    # code to execute   # 2. Indented body (4 spaces)

for i in range(1, 6):
    print("The value of i is:", i)