
num = [15, 18, 21]
for i in range(1, 51):
    if i in num:
        continue
    if i%3 == 0:
        print(i, "is a multiple of 3")


# using operator:
for i in range(1, 51):
    if i == 24 or i == 30:
        continue
    if i % 3 == 0:
        print(i, "is a multiple of 3")

    