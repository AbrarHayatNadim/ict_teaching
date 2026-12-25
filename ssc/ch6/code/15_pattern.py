# Nested loop: the inner loop runs completely for each turn of the outer loop
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()
