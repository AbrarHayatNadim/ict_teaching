# Programming Language: Worked examples

## Solved examples

Think about the answer first, then click to see it worked out.

**1. What are the differences between a compiler and an interpreter?**

1. A compiler translates the whole program at once and produces an executable; an interpreter translates and runs one line at a time.
2. A compiled program runs faster; an interpreter makes errors easier to find, because it stops at the exact line.
3. C uses a compiler; Python uses an interpreter.

**2. Write an algorithm and describe a flowchart to convert Celsius to Fahrenheit.**

1. Algorithm: 1. Start. 2. Input C. 3. F = 1.8 × C + 32. 4. Print F. 5. End.
2. Flowchart: oval (Start) → parallelogram (input C) → rectangle (F = 1.8 * C + 32) → parallelogram (print F) → oval (End).

**3. What does this print? `int a = 12, b = 5; printf("%d %d", a / b, a % b);`**

1. a / b with two ints drops the fraction: 2.
2. a % b is the remainder: 2.
3. Output: **2 2**

**4. Write a program that reads marks and prints the grade (A+ for 80+, A for 70+, … F below 33).**

1. Use an else-if chain from the highest grade down, so only the first true condition runs.
2. See program 07_grade.c in the demo; with input 75 it prints “Your grade is A”.

**5. For the grade program, what is printed for 98, 80, 79, 64, 37, 23 and −20?**

1. 98 → A+; 80 → A+; 79 → A; 64 → A−; 37 → D; 23 → F; −20 → F.
2. Note: −20 is not a valid mark; a better program would first check 0 ≤ marks ≤ 100.

**6. What is the output? `int a, s = 0; for (a = 1; a <= 5; a = a + 1) s = s + a; printf("%d", s);` What change makes the sum of odd numbers 1+3+5+…+29?**

1. s = 1 + 2 + 3 + 4 + 5 = **15**.
2. Start at 1, go to 30, and step by 2: `for (a = 1; a <= 30; a = a + 2)`, giving 225.

**7. Rewrite with a for loop: `i = 0; while (i < 5) { printf("Hi\n"); i = i + 1; }`**

1. `for (i = 0; i < 5; i = i + 1) printf("Hi\n");`
2. The initialisation, condition and increment move into the for line.

**8. An array holds 5, 8, 1, 9, 4, 10. Write the steps to find 4 by linear search.**

1. Compare index 0 (5) with 4: no. Index 1 (8): no. Index 2 (1): no. Index 3 (9): no.
2. Index 4 (4): yes → found at index 4; stop (break).
3. If the loop reaches the end without a match, print 'not found'.

**9. Find the GCD of 8 and 3 using Euclid's method, showing the steps.**

1. (8, 3): 8 % 3 = 2 → (3, 2).
2. 3 % 2 = 1 → (2, 1).
3. 2 % 1 = 0 → (1, 0).
4. When the second number is 0, the first is the GCD: **1**. (Try it in the tracer.)

**10. Why is `int` enough for a roll number but not for Bangladesh's population in some older systems?**

1. A 4-byte int holds up to about 2.1 billion, which is enough for a roll number and for 170 million people.
2. On old 2-byte int systems the limit was 32,767, which would overflow; that is why the size of data types matters.
