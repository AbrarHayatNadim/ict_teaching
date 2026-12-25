# Problem Solving through Programming: Practice questions

## Questions and answers

### Multiple choice

Click an answer for instant feedback.

**1. The role of a translator is… (i) converting all instructions into machine code at once (ii) converting instructions one by one (iii) converting machine code into Python**  
a. i and ii  b. ii and iii  c. i and iii  d. i, ii and iii  
Answer: a. i and ii. Compilers do (i), interpreters do (ii).

**2. Which function displays text on the monitor in Python?**  
a. printf()  b. print()  c. print  d. println()  
Answer: b. print(). print() with brackets.

**3. Which is a valid Python variable name?**  
a. 9abc  b. $variable  c. print  d. National_ID  
Answer: d. National_ID. 9abc starts with a digit, $variable has a symbol, and print is the built-in function's name, which you should never reuse.

**4. If y = int(2.8), what does print(y) show?**  
a. 2.8  b. 2  c. 28  d. 3  
Answer: b. 2. int() cuts off the decimal part.

**5. a = 5, b = 2, y = a % b. What does print(y) show?**  
a. 1  b. 2  c. 3  d. 2.5  
Answer: a. 1. % gives the remainder.

**6. How many times will this print ICT? `for i in range(1, 6): print('ICT')`**  
a. 1  b. 5  c. 6  d. 3  
Answer: b. 5. 1 to 5: five times.

**7. Which translator converts one line at a time?**  
a. Compiler  b. Interpreter  c. Assembler  d. Editor  
Answer: b. Interpreter. Python uses an interpreter.

**8. What is the data type of 73.07?**  
a. int  b. float  c. str  d. bool  
Answer: b. float. A number with a decimal point.

**9. input() always returns a value of type…**  
a. int  b. float  c. str  d. bool  
Answer: c. str. Convert with int() or float() for arithmetic.

**10. Which operator checks whether two values are equal?**  
a. =  b. ==  c. !=  d. :=  
Answer: b. ==. = stores a value; == compares.

**11. What ends an if condition line in Python?**  
a. a semicolon  b. a colon  c. a comma  d. a full stop  
Answer: b. a colon. if mark >= 33:

**12. range(2, 11, 3) gives…**  
a. 2, 5, 8  b. 2, 5, 8, 11  c. 3, 6, 9  d. 2, 3, 4  
Answer: a. 2, 5, 8. Start 2, add 3, stop before 11.

**13. Which statement skips the rest of the current turn of a loop?**  
a. break  b. continue  c. pass  d. stop  
Answer: b. continue. break would leave the loop.

**14. What is printed? `for i in range(10):` / `if i == 3: break` / `print(i, end=' ')`**  
a. 0 1 2  b. 0 1 2 3  c. 1 2 3  d. 3  
Answer: a. 0 1 2. The loop stops before printing 3.

**15. Python treats Mark and mark as…**  
a. the same variable  b. two different variables  c. an error  d. keywords  
Answer: b. two different variables. Python is case-sensitive.

### Short questions

**1. What are a compiler and an interpreter?**

Both are translators that turn a program into machine code. A compiler translates the whole program at once; an interpreter translates and runs it line by line.

**2. What is machine code?**

Instructions made of 0s and 1s that a processor understands directly.

**3. Write a Python program using a while loop to display NCTB three times.**

count = 1; while count <= 3: print("NCTB"); count = count + 1 (with the last two lines indented inside the loop).

**4. Write a program to calculate the sum of all positive numbers from 1 to 50.**

total = 0; for i in range(1, 51): total = total + i; print(total). It prints 1275.

**5. What is type casting? Give an example.**

Changing a value from one data type to another, for example int("25") turns the text '25' into the number 25.

### Creative questions

Board format: (a) knowledge, (b) understanding, (c) application, (d) higher-order thinking. Try first, then open the solution.

> **Question 1.** Mr. Rahman wants a program for his class: it reads a student's marks and prints the letter grade (A+ for 80 or more, A for 70–79, A− for 60–69, B for 50–59, C for 40–49, D for 33–39, otherwise F). (a) What is a variable? (b) Why must we write int(input()) for the marks? (c) Write the program. (d) Mr. Rahman says if … elif is better than many separate if statements here. Explain why.

**Solution to question 1**

1. (a) A named place in memory that stores a value, which can be changed.
2. (b) input() gives text (a string); int() converts it to a number so we can compare it with 80, 70 and so on.
3. (c) mark = int(input("Marks: ")); if mark >= 80: grade = "A+"; elif mark >= 70: grade = "A"; elif mark >= 60: grade = "A-"; elif mark >= 50: grade = "B"; elif mark >= 40: grade = "C"; elif mark >= 33: grade = "D"; else: grade = "F"; print("Grade:", grade). (See 09_grade.py.)
4. (d) With elif, the checks stop at the first true condition, so a mark of 85 gets only A+. With separate ifs, 85 would also satisfy ≥70, ≥60… and the grade would be overwritten (ending as D) unless every condition had both upper and lower limits. elif is shorter, faster and less error-prone.

> **Question 2.** Nadia wants to print the multiplication table of any number, then the sum of 1 to 100, and finally the numbers 1 to 10 without 4. (a) What is a loop? (b) What is the difference between break and continue? (c) Write the program for the multiplication table. (d) Which loop, for or while, suits each of Nadia's three tasks? Justify.

**Solution to question 2**

1. (a) A statement that repeats a block of code several times.
2. (b) break leaves the loop completely; continue skips only the current turn and goes on with the next.
3. (c) num = int(input("Enter a number: ")); for i in range(1, 11): print(num, "x", i, "=", num * i).
4. (d) Table: for, because exactly 10 lines are needed. Sum 1–100: either works; for i in range(1, 101) is shortest, while is fine with a counter. Skipping 4: for with continue when num == 4, because the range is known. While loops are best when the number of turns is not known in advance, such as repeating until the user types 0.
