# Odd numbers from 1 to 20, two ways
for i in range(1, 21):
    if i % 2 != 0:
        print(i, end=" ")
print()
for i in range(1, 21, 2):   # start at 1, jump by 2
    print(i, end=" ")
print()
