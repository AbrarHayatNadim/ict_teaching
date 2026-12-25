# Problem Solving through Programming: Worked examples

## Solved examples

Think about the answer first, then click to see it worked out.

**1. What is the difference between a compiler and an interpreter?**

1. A compiler translates the whole program into machine code at once; if there is any error, it does not run.
2. An interpreter translates and runs one line at a time and stops at the first error. Python uses an interpreter.

**2. Which of these variable names are valid? (i) National_ID (ii) 9abc (iii) $price (iv) print (v) _total**

1. Valid: National_ID and _total.
2. 9abc starts with a digit; $price has a symbol. print is the name of Python's built-in function: Python allows it, but using it as a variable breaks print(), so avoid it.

**3. What does this print? `y = int(2.8)` then `print(y)`**

1. int() cuts off the decimal part; it does not round.
2. Output: **2**

**4. a = 5, b = 2. What do a % b, a / b and a // b give?**

1. a % b = 1 (5 divided by 2 leaves 1).
2. a / b = 2.5.
3. a // b = 2 (whole-number part).

**5. Write a program that reads two numbers and prints their sum.**

1. `num1 = int(input("First number: "))`
2. `num2 = int(input("Second number: "))`
3. `print("Sum:", num1 + num2)`
4. With 50 and 100 it prints Sum: 150.

**6. Write a program to tell whether a number is even or odd.**

1. `num = int(input("Enter a number: "))`
2. `if num % 2 == 0:` print even, `else:` print odd.
3. With 67 it prints: 67 is odd.

**7. Is 1900 a leap year? Is 2024? Explain with the rule.**

1. Rule: divisible by 400, or divisible by 4 but not by 100.
2. 1900 is divisible by 100 but not by 400, so it is **not** a leap year.
3. 2024 is divisible by 4 and not by 100, so it **is** a leap year.

**8. How many times does `for i in range(1, 6): print('ICT')` print ICT?**

1. range(1, 6) gives 1, 2, 3, 4, 5: five numbers (6 is not included).
2. So ICT is printed **5 times**.

**9. Write a program using a while loop to print “NCTB” three times.**

1. `count = 1`
2. `while count <= 3:`
3. `print("NCTB")`
4. `count = count + 1`

**10. Write a program to find the sum of all whole numbers from 1 to 50.**

1. `total = 0`
2. `for i in range(1, 51):`   `total = total + i`
3. `print(total)`
4. Output: 1275 (check: 50 × 51 ÷ 2 = 1275).
