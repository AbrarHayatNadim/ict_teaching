# continue skips the rest of this turn and goes to the next one
for num in range(1, 11):
    if num == 4:
        continue
    print(num, end=" ")
print()
print("4 was skipped")
