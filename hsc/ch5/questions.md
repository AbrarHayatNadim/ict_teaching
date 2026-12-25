# Programming Language: Practice questions

## Questions and answers

### Multiple choice

Click an answer for instant feedback.

**1. What is used in C to store many values of the same type?**  
a. Function  b. Pointer  c. Structure  d. Array  
Answer: d. Array. An array holds elements of one type.

**2. What is the next step after you build an algorithm and a flowchart?**  
a. Debugging  b. Coding  c. Problem solving  d. Deployment  
Answer: b. Coding. Plan, then code, then test.

**3. Which is a valid C variable name?**  
a. Student-name  b. Student name  c. Studentname  d. 2student  
Answer: c. Studentname. No hyphen, no space, no leading digit.

**4. int a = 3, b; b = 2*a; What is b?**  
a. 3  b. 4  c. 5  d. 6  
Answer: d. 6. 2 × 3 = 6.

**5. Which format specifier prints a double?**  
a. %d  b. %lf  c. %c  d. %s  
Answer: b. %lf. %lf for double, %f for float.

**6. Which language is called mid-level?**  
a. Machine  b. Assembly  c. C  d. SQL  
Answer: c. C. C works close to hardware but is readable.

**7. SQL is a…**  
a. machine language  b. assembly language  c. 4th generation language  d. mid-level language  
Answer: c. 4th generation language. You say what you want, not how.

**8. Execution of a C program starts at…**  
a. the first line  b. #include  c. main()  d. return 0  
Answer: c. main(). main is the entry point.

**9. What does 17 % 5 give in C?**  
a. 3  b. 2  c. 3.4  d. 85  
Answer: b. 2. The remainder.

**10. Which loop runs its body at least once?**  
a. for  b. while  c. do-while  d. none  
Answer: c. do-while. It checks the condition after the body.

**11. int a, s = 0; for (a = 1; a <= 5; a = a + 1) s = s + a; What is printed?**  
a. 0  b. 1  c. 5  d. 15  
Answer: d. 15. 1 + 2 + 3 + 4 + 5.

**12. In int marks[5], the last element is…**  
a. marks[5]  b. marks[4]  c. marks[0]  d. marks[6]  
Answer: b. marks[4]. Indexes run 0 to n−1.

**13. Every C string ends with…**  
a. a space  b. '\n'  c. '\0'  d. a semicolon  
Answer: c. '\0'. The null character marks the end.

**14. Which header file contains sqrt() and pow()?**  
a. stdio.h  b. string.h  c. math.h  d. conio.h  
Answer: c. math.h. Compile with -lm on Linux.

**15. What does (age >= 18 && age <= 35) check?**  
a. age below 18  b. age between 18 and 35  c. age above 35  d. age equal to 18 only  
Answer: b. age between 18 and 35. && needs both conditions to be true.

### Short questions

**1. What is a programming language?**

A set of words, symbols and rules for writing instructions that a computer can carry out after translation.

**2. What is a compiler?**

A translator that checks a whole high-level program for errors and converts it into machine code at once.

**3. What is an algorithm?**

A finite list of clear, ordered steps for solving a problem.

**4. What is the difference between k++ and ++k?**

Both add 1 to k. ++k adds first and then uses the new value; k++ uses the old value and then adds. In b = k++, b gets the old k; in b = ++k, b gets the new k.

**5. Why is C called case-sensitive?**

C treats capital and small letters as different, so Sum, SUM and sum are three different names, and Main is not main.

**6. What are reserved keywords?**

Words with a special meaning in C, such as int, if, for, return; they cannot be used as variable or function names.

### Creative questions

Board format: (a) knowledge, (b) understanding, (c) application, (d) higher-order thinking. Try first, then open the solution.

> **Question 1.** Adnan wants to find the GCD of two numbers but cannot see how. His teacher breaks the problem into small steps, and Adnan understands. (a) What is a programming language? (b) Why do programmers break a problem into smaller steps? (c) Write a C solution for Adnan's problem. (d) Find the GCD of 8 and 3 with your program, showing each step.

**Solution to question 1**

1. (a) A set of rules and words for writing instructions that a computer can follow after translation.
2. (b) Small steps are easier to understand, write, test and debug; this is the idea behind algorithms and flowcharts.
3. (c) Euclid's method: read a and b; while b is not 0: r = a % b, a = b, b = r; print a. while (b != 0) { r = a % b; a = b; b = r; } printf("%d\n", a);
4. (d) (8, 3) → r = 2 → (3, 2) → r = 1 → (2, 1) → r = 0 → (1, 0). b is 0, so GCD = 1.

> **Question 2.** In a college sports day, class 11 students are divided into three groups: roll 1–30 group A, roll 31–60 group B, roll 61–100 group C. (a) What is a program? (b) Explain why C is case-sensitive. (c) Write an algorithm for grouping by roll number. (d) Write a C program for the grouping and explain what you did.

**Solution to question 2**

1. (a) A set of instructions in a programming language that a computer carries out to do a task.
2. (b) C compares names letter by letter, including capitalisation, so Roll and roll are different identifiers; keywords must be written in small letters.
3. (c) 1. Start. 2. Input roll. 3. If 1 ≤ roll ≤ 30, print A; else if 31 ≤ roll ≤ 60, print B; else if 61 ≤ roll ≤ 100, print C; else print 'invalid'. 4. End.
4. (d) int roll; scanf("%d", &roll); if (roll >= 1 && roll <= 30) printf("Group A\n"); else if (roll >= 31 && roll <= 60) printf("Group B\n"); else if (roll >= 61 && roll <= 100) printf("Group C\n"); else printf("Invalid roll\n"); The && operator checks both ends of each range, and the else-if chain stops at the first matching group.

> **Question 3.** Maisha's father has a fever; the thermometer shows 103°F, while the room temperature is 30°C. (a) What is a data type? (b) In what way are interpreters better than compilers? (c) Write a program to convert Fahrenheit to Celsius. (d) “For this program a flowchart is enough, not an algorithm.” Explain.

**Solution to question 3**

1. (a) It tells the compiler what kind of value a variable holds and how much memory it needs, such as int, float, double, char.
2. (b) An interpreter runs line by line and stops at the exact faulty line, so mistakes are easier to find while learning; no separate compile step is needed.
3. (c) double F, C; scanf("%lf", &F); C = (F - 32) * 5 / 9; printf("%.1lf\n", C); /* 103 F -> 39.4 C */
4. (d) The problem is a straight line of steps (input, one formula, output), so a flowchart shows it completely at a glance. Algorithms and flowcharts carry the same information; for longer problems with many decisions, a written algorithm is clearer to prepare first.
