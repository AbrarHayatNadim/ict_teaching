# Programming Language: lesson video scripts

Each topic on the web page starts with a short interactive video. These are the words of every scene, so the lesson can also be told in class without a screen. Questions marked **Your turn** stop the video until the student answers.

## 1. Language levels: from 0s and 1s to English

1. At the bottom is **machine language**: only 0s and 1s. The processor understands it directly, but people find it almost unreadable.
2. **Assembly** replaced numbers with short words like MOV and ADD. **C**, a mid-level language, is readable yet close to the hardware.
3. **High-level** languages like Python and Java read almost like English. At the top, **4GL** such as SQL: you say what you want, not how.
   - **Your turn:** Which language does the processor understand directly? (Python / Machine language / SQL). Answer: **Machine language**. Everything else must be translated into it.

## 2. Translators: compiler and interpreter

1. A **translator** turns our code into 0s and 1s. An **assembler** does it for assembly language.
2. A **compiler** is like translating a whole book before printing: it checks everything, and only if there are no errors does it make the program (.exe). Fast to run. C uses one.
3. An **interpreter** is a live translator at a speech: one sentence at a time. It stops at the first wrong line, which makes mistakes easy to find. Python uses one.
   - **Your turn:** Which translator checks the whole program before running it? (Compiler / Interpreter). Answer: **Compiler**. It translates all at once.

## 3. Five steps to a program

1. Before cooking a new dish you understand what is wanted and write the recipe. Programmers first **understand** the problem, then write an **algorithm** and draw a **flowchart**.
2. Then they **code**, **test** with many cases and **debug** (fix mistakes), and finally **release** it with a user manual.
3. Big projects follow a model. In the **waterfall model** work flows down one step at a time, like water over steps: analysis, design, coding, testing, deployment, maintenance.
   - **Your turn:** Finding and fixing mistakes in a program is called… (debugging / deploying / designing). Answer: **debugging**. A bug is a mistake; debugging removes it.

## 4. Algorithms and flowcharts

1. An **algorithm** is a recipe in numbered steps. Going to college: is the bicycle OK? If yes, ride; if no, take a rickshaw. Then you reach college.
2. A **flowchart** draws the same steps. Oval: start and end. Rectangle: an action. Diamond: a yes/no question. Parallelogram: input or output.
   - **Your turn:** Which flowchart symbol asks a yes/no question? (Oval / Rectangle / Diamond). Answer: **Diamond**. Two arrows leave it: yes and no.

## 5. Your first C program

1. **#include &lt;stdio.h&gt;** brings in a toolbox, a header file, that contains printf and scanf.
2. Every C program has one front door, **main()**. The computer always enters there and follows the steps inside the curly brackets.
3. **printf** prints the text; **\n** moves to a new line. Every instruction ends with a **semicolon**.
4. **return 0;** closes the door and tells the computer everything went well.
   - **Your turn:** Where does every C program start running? (at #include / at main() / at return 0). Answer: **at main()**. main is the entry point.

## 6. Data types: the right jar for each thing

1. A **char** jar holds one character, like 'A'. An **int** jar holds a whole number. **float** and **double** hold numbers with a point; double is bigger and more precise.
2. To print them, printf needs a **format specifier**: %c for char, %d for int, %f for float, %lf for double.
3. Name rules: letters, digits and _; never start with a digit; no spaces; and not a **keyword** such as int or for. C is case-sensitive: sum and Sum are different.
   - **Your turn:** Which format specifier prints an int? (%c / %d / %lf). Answer: **%d**. d for decimal integer.

## 7. Input, output and operators

1. **printf** is the program's mouth: it speaks. **scanf** is its ears: it listens to what you type.
2. In **scanf("%d", &amp;n);** the &amp; gives the address of the jar n, so scanf knows where to put the number.
3. Arithmetic: + − * / and % for remainder. Careful: two ints divide without the fraction. 12 / 5 is 2, but 12.0 / 5 is 2.4.
   - **Your turn:** What does 12 / 5 give when both are int? (2.4 / 2 / 3). Answer: **2**. Integer division drops the fraction.

## 8. if, else and logical operators

1. **if** is a guard at a gate: if marks &gt;= 33, print 'pass'; **else**, print 'fail'.
2. An **else-if chain** asks in order: 80 or more? 70 or more? … The first true one runs, and the rest are skipped.
3. **&amp;&amp;** means both must be true: age &gt;= 18 &amp;&amp; age &lt;= 35. **||** means at least one. **!** turns true into false.
   - **Your turn:** age is 40. Is (age >= 18 && age <= 35) true? (true / false). Answer: **false**. 40 is not ≤ 35, and && needs both.

## 9. Loops: while, do-while and for

1. **while** checks first, then jumps: 'while i &lt; 5, print and add 1'. If the condition is false at the start, it never runs.
2. **do-while** jumps first and checks after, so the body always runs at least once.
3. **for** puts everything in one line: start, condition, step. for (n = 1; n &lt;= 100; n++) adds 1 to 100 and gets 5050.
   - **Your turn:** Which loop always runs at least once? (while / for / do-while). Answer: **do-while**. It checks after the body.

## 10. Arrays: a row of numbered lockers

1. **int marks[5];** is a row of 5 lockers under one name. The first locker is number **0**, so the last is number 4.
2. marks[2] means 'the locker numbered 2', which holds 76. A for loop from 0 to 4 visits every locker.
3. To reverse, swap the first and last, then the second and second-last, using a spare bowl, **temp**, like pouring ice-cream through a third bowl.
   - **Your turn:** In int a[5], which is the last element? (a[5] / a[4] / a[1]). Answer: **a[4]**. Indexes go from 0 to n−1.

## 11. Strings: letters in a row

1. C has no special string type. A word is stored as a row of characters, a **char array**.
2. At the end sits an invisible marker, **'\0'**, the null character, which says 'the word ends here'. So char name[80] holds at most 79 letters.
3. To find the length, count until you meet '\0': Bangla has 6. Or use the ready-made functions **strlen** and **strcmp** from string.h.
   - **Your turn:** What marks the end of every C string? (a space / '\0' / a full stop). Answer: **'\0'**. The null character.

## 12. Functions: machines you build once

1. A function is a machine: put something in, get something out. **sqrt** takes 16 and gives back 4.
2. Many machines come ready-made in **header files**: printf in stdio.h, sqrt and pow in math.h, strlen in string.h.
3. You can build your own: write a **prototype** before main, call it inside main, and write its body after main. celsius_to_fahrenheit(37) returns 98.6.
   - **Your turn:** Which header file has sqrt() and pow()? (stdio.h / math.h / string.h). Answer: **math.h**. Mathematical functions live in math.h.
