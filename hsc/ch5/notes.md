# Programming Language: Notes

## Lessons: video, simple words and notes

Press play on a video, or step through it with the arrows. Each video stops with a question for you. Tick “Read aloud” to hear it.

### 1. Programming languages and their levels

> **In simple words:** Talking to a computer in 0s and 1s is like talking to someone in Morse code. Over the years we invented friendlier languages, closer and closer to English, and translators do the rest.

*Video: levels (see videos.md, or play it on the web page)*

| Level | What it is | Example |
|---|---|---|
| Machine language | Only 0s and 1s; the processor runs it directly; very hard for people. | 10110000 01100001 |
| Assembly language | Short English words (mnemonics) such as MOV, ADD; needs an **assembler**. | MOV A, 5 |
| Mid-level | Works close to hardware but is readable; used for operating systems and apps. | C |
| High-level | Close to English; easy to learn and portable. | Fortran, COBOL, C++, Java, Python |
| 4th generation (4GL) | Very close to human language; say *what* you want, not how. | SQL |

A few dates from the textbook: Fortran 1954–57; C 1972 (Dennis Ritchie, Bell Labs); C++ 1983 (Bjarne Stroustrup, adds classes); Python 1991 (Guido van Rossum); Java 1995 (Sun Microsystems, “write once, run anywhere”). Ada Lovelace is honoured as the first programmer.

### 2. Translator programs

> **In simple words:** A translator turns our language into the computer's 0s and 1s. A compiler translates the whole book before anyone reads it; an interpreter translates line by line as the speaker talks.

*Video: trans (see videos.md, or play it on the web page)*

- **Assembler**: converts assembly language to machine code.
- **Compiler**: checks the whole program for syntax errors and, if there are none, converts all of it to machine code at once (an **.exe** file on Windows). Finding errors is harder, but the finished program runs fast. C uses a compiler.
- **Interpreter**: translates and runs one statement at a time, stopping at the first error. Easier to find mistakes, but slower to run. Python uses an interpreter.

### 3. Program structure and the steps of developing a program

> **In simple words:** Before cooking, you plan the dish and write the recipe. Programmers do the same: understand the problem, write the steps (algorithm), draw them (flowchart), then code, test and serve.

*Video: steps (see videos.md, or play it on the web page)*

- A good **program structure** is readable, follows conventions and has clear parts; a bad one is tangled and hard to change.
- **Steps**: (1) understand the problem in detail; (2) make an algorithm and flowchart; (3) write the code; (4) test and **debug** (find and fix mistakes, using test cases); (5) release, with a user manual.
- **Program design models** organise big projects. In the **waterfall model** the work flows one stage at a time: requirement analysis → design → coding → testing → deployment → maintenance. Others: prototype, spiral, V-model.

### 4. Algorithms and flowcharts

> **In simple words:** An algorithm is a recipe written in numbered steps. A flowchart is the same recipe drawn as boxes and arrows, so you can see the path at a glance.

*Video: algo (see videos.md, or play it on the web page)*

Example algorithm: a student going to college.

1. Is the bicycle working? If yes, go to step 4.
2. Collect rickshaw fare from parents.
3. Get on a rickshaw and start for college; go to step 5.
4. Get on the bicycle and start for college.
5. You have reached college.

| Symbol | Meaning |
|---|---|
| Oval | Start / End |
| Parallelogram | Input / Output |
| Rectangle | Process (a calculation or action) |
| Diamond | Decision (yes/no) |
| Circle | Connector (joins flows) |
| Arrows | Direction of flow |

### 5. Your first C program

> **In simple words:** Every C program is a house with one front door called main(). The computer always walks in through main and follows the instructions inside, top to bottom.

*Video: cbasic (see videos.md, or play it on the web page)*

To write C, install a compiler or an **IDE** such as Code::Blocks (free), Dev-C++ or VS Code. Save files with the **.c** extension.

```c
#include <stdio.h>

int main()
{
    printf("Hello World!\n");
    return 0;
}
```

- `#include <stdio.h>` brings in the **header file** that defines input/output functions such as printf and scanf.
- Execution starts at **main()**; its body is between **{** and **}**. A program has only one main.
- **printf()** prints text; `\n` starts a new line. Every statement ends with a **semicolon**.
- `return 0;` ends main and tells the system the program finished normally.
- **Comments**: `// one line` or `/* several lines */`; the compiler ignores them.

### 6. Data types, variables and keywords

> **In simple words:** Variables are labelled jars, and the data type says what kind of jar: a small one for a single letter (char), one for whole numbers (int), and bigger ones for numbers with a point (float, double).

*Video: ctypes (see videos.md, or play it on the web page)*

| Type | Holds | Size (typical) | Format specifier |
|---|---|---|---|
| char | one character: 'A', '9', '!' | 1 byte (256 values) | %c |
| int | whole numbers, about −2,147,483,648 to 2,147,483,647 | 4 bytes | %d |
| float | numbers with a fraction | 4 bytes | %f |
| double | fractions with more range and precision | 8 bytes | %lf |

- `ch = 'x';` is an **assignment**. Character values go in single quotes.
- **Variable names**: letters, digits and _ (the textbook also mentions $); must not start with a digit; no spaces; case-sensitive (AAA, AaA and aaa are different); not a keyword. Right: age, final_result, student_1_marks. Wrong: 0student, final result, greetings!, my,name.
- C has 32 **keywords** you cannot use as names, for example int, float, char, if, else, for, while, do, return, break, continue, switch, void.

### 7. Operators, expressions, input and output

> **In simple words:** printf is the program's mouth and scanf its ears. The & sign in scanf gives the address of the jar, so scanf knows where to put what you type.

*Video: io (see videos.md, or play it on the web page)*

- Arithmetic: **+ − * /** and **%** (remainder). With two ints, / drops the fraction: 12 / 5 = 2. Use 12.0 / 5 for 2.4.
- `result = number1 + number2;`: number1 + number2 is an **expression**; the whole line is a **statement**.
- Shortcuts: `a += b` means a = a + b; `i++` means i = i + 1.
- **Input**: `scanf("%d %d", &n1, &n2);` reads two integers. Note the **&** before each variable.

```c
double C, F;
scanf("%lf", &C);
F = 1.8 * C + 32;
printf("%lf\n", F);
```

### 8. Conditions: if, else and logical operators

> **In simple words:** if is a guard at a gate: 'If you have a ticket, come in; else, wait outside.' && means both conditions must be true; || means at least one.

*Video: cif (see videos.md, or play it on the web page)*

- Relational operators: **==** equal, **!=** not equal, **> >= < <=**. They give true (1) or false (0).
- `if (condition) { ... } else { ... }`; an **else-if chain** checks several conditions in order and runs only the first true block.
- Logical operators: **&&** (and: both true), **||** (or: at least one true), **!** (not: reverses).

| A | B | A && B | A || B | !A |
|---|---|---|---|---|
| T | T | T | T | F |
| T | F | F | T | F |
| F | T | F | T | T |
| F | F | F | F | T |

### 9. Loops: while, do-while and for

> **In simple words:** A loop is skipping rope: keep jumping while the count is less than 100. while checks before each jump; do-while jumps once first and then checks.

*Video: cloop (see videos.md, or play it on the web page)*

- **while (condition) { ... }**: checks first; may run zero times.
- **do { ... } while (condition);**: runs the body at least once (exit-controlled loop); note the semicolon at the end.
- **for (initialisation; condition; increment) { ... }**: all the counter control in one line; best when the number of turns is known.
- **continue** skips the rest of the current turn; **break** leaves the loop. A loop inside a loop is a **nested loop**.

```c
int n, sum = 0;
for (n = 1; n <= 100; n = n + 1)
    sum = sum + n;
printf("Result: %d\n", sum);   /* 5050 */
```

### 10. Arrays

> **In simple words:** An array is a row of numbered lockers, all the same size. The first locker is number 0, so in a row of 5 the last is number 4.

*Video: carray (see videos.md, or play it on the web page)*

- `int marks[5];` declares 5 integers of the same type under one name. Elements are `marks[0]` to `marks[4]`: the **index** starts at 0, so the last is n−1.
- Shortcut: `int marks[] = {87, 82, 76, 85, 88};` (the compiler counts the elements).
- Loops process arrays: `for (i = 0; i < 5; i++) scanf("%d", &marks[i]);`
- A local variable starts with a **garbage value**, so set `sum = 0` before adding.
- **Swapping** needs a third variable: temp = a; a = b; b = temp; (like pouring ice-cream through a third bowl). Reversing an array swaps the first with the last, the second with the second-last, and so on.
- **Linear search**: check each element in turn until the key is found (then break) or the end is reached.

### 11. Strings

> **In simple words:** A string is a row of character lockers, and the last locker always holds an invisible full stop, '\0', that says 'the word ends here'.

*Video: cstring (see videos.md, or play it on the web page)*

- C has no separate string type: a string is a **char array**, ending with the **null character '\0'**. So `char name[80];` can hold 79 letters.
- `scanf("%s", name);` reads a word (no & needed for arrays; it stops at a space). `printf("%s", name);` prints it.
- “Bangla” is stored as 'B','a','n','g','l','a','\0' at indexes 0–6.
- Length by loop: count until name[i] == '\0'. Library: **strlen(name)** and **strcmp(s1, s2)** (0 if equal, positive if s1 comes later in dictionary order, negative if earlier) from `<string.h>`.

### 12. Functions

> **In simple words:** A function is a machine you build once: put something in, get something out, and use it as often as you like without rebuilding it. printf is a function someone else built for you.

*Video: cfunc (see videos.md, or play it on the web page)*

- A **function** is a named block of code that does one job; you can call it many times.
- **Library functions** come with C in header files: printf/scanf (stdio.h), sqrt and pow (math.h: compile with -lm), strlen and strcmp (string.h).
- To use a function, know what it does, what it takes (**parameters/arguments**) and what it returns. `double sqrt(double arg)` takes a double and returns a double. A function that returns nothing has type **void**.
- **User-defined** function: declare a **prototype** before main, call it, and write the definition after main.

```c
float celsius_to_fahrenheit(float celsius);   /* prototype */

int main()
{
    float c;
    scanf("%f", &c);
    printf("%.1f\n", celsius_to_fahrenheit(c));
    return 0;
}

float celsius_to_fahrenheit(float celsius)
{
    return (celsius * 9 / 5) + 32;
}
```
