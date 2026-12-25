# Problem Solving through Programming: Notes

## Lessons: video, simple words and notes

Press play on a video, or step through it with the arrows. Each video stops with a question for you. Tick “Read aloud” to hear it.

### 1. Problem solving and programming languages

> **In simple words:** A computer only understands 0 and 1, like a person who speaks only one language. A programming language is a language both we and a translator understand, and the translator turns it into 0s and 1s.

*Video: lang (see videos.md, or play it on the web page)*

- **Problem solving** means understanding the problem, thinking of ways to solve it, choosing the best one and carrying it out. A program is a list of exact steps for the computer.
- **Machine code** (machine language) is made only of 0s and 1s; it is the only thing a processor understands directly.
- **Programming languages** such as C, C++, Java and Python let us write instructions in words and symbols. A **translator** converts them into machine code.
- **Compiler**: translates the *whole* program at once; if there is any error, nothing runs until it is fixed.
- **Interpreter**: translates and runs *one line at a time*, and stops at the first line with an error. Python uses an interpreter.
- All languages share the same basic ideas; once you learn one, others are easier. Python is a good first language: its rules are simple, and it is used for web development, data science and automation.

### 2. Starting with Python: print()

> **In simple words:** print() is how a program speaks: whatever you put inside the brackets appears on the screen.

*Video: start (see videos.md, or play it on the web page)*

1. Download Python from **python.org/downloads** and install it (tick “Add python.exe to PATH”).
2. Install an easy editor, **Thonny** (thonny.org). Write code in the top part, press **Run** (the green button), and the output appears in the **Shell** at the bottom. Save the file with a name ending in `.py`.

```c
print("Hello, World!")
print("আমি বাংলাদেশকে ভালোবাসি")
```

Text (a **string**) goes inside quotes, single or double. Bangla works too.

### 3. Variables and their names

> **In simple words:** A variable is a labelled jar in the kitchen. The label is its name, and whatever is inside is its value. You can empty the jar and fill it with something new.

*Video: var (see videos.md, or play it on the web page)*

- A **variable** stores a value in memory under a name. `age = 15` puts 15 into the variable *age*. The **=** sign means **assign** (store), not “equals” as in maths.
- Giving a new value replaces the old one: after `age = 15` then `age = 16`, age holds 16.

| Rule | Wrong | Right |
|---|---|---|
| One word: no spaces (use _ instead) | my variable | my_variable |
| Must start with a letter or _ | 9abc | abc9, _total |
| No symbols such as @ $ % ! . | $price, z!yan | price, zyan |
| Not a keyword (if, for, True…); also avoid built-in names such as print | for, print | for_count, my_print |
| Case-sensitive | `Mark` and `mark` are two different variables |

Python 3.10 has 35 **keywords**, such as False, True, None, and, or, not, if, elif, else, for, while, break, continue, def, return and import.

### 4. Data types and type casting

> **In simple words:** Different jars for different things: one for whole eggs (int), one for milk measured in litres (float), one for words (str), and a switch that is only on or off (bool).

*Video: types (see videos.md, or play it on the web page)*

| Type | Holds | Example |
|---|---|---|
| int | whole numbers | `roll = 5` |
| float | numbers with a decimal point | `height = 1.52` |
| str | text, inside quotes | `name = 'Rina'` |
| bool | True or False only | `passed = True` |

- `type(x)` tells you the type of x: `type(73.07)` gives <class 'float'>.
- **Type casting** changes the type: `int(2.8)` → 2 (the decimal part is cut, not rounded); `float(3)` → 3.0; `str(45)` → '45'; `int("12")` → 12.

### 5. Taking input

> **In simple words:** input() is how a program listens: it waits for you to type something and press Enter.

*Video: input (see videos.md, or play it on the web page)*

- `name = input("Your name: ")` shows the message, waits, and stores what you type.
- input() always gives a **string**, even if you type 25. To do arithmetic, convert it: `age = int(input("Age: "))` or `float(input(...))`.
- print() can show several things separated by commas: `print("This is your number:", num)`. Text goes in quotes; variable names do not.

### 6. Arithmetic operators

> **In simple words:** Python is a calculator: + adds, - subtracts, * multiplies, / divides, and % tells you what is left over, like the eggs left after filling egg boxes.

*Video: arith (see videos.md, or play it on the web page)*

| Operator | Meaning | Example (a = 17, b = 5) |
|---|---|---|
| + | add | a + b = 22 |
| − | subtract | a − b = 12 |
| * | multiply | a * b = 85 |
| / | divide (always a float) | a / b = 3.4 |
| % | remainder (modulus) | a % b = 2 |
| // | whole-number division | a // b = 3 |
| ** | power | b ** 2 = 25 |

### 7. Comparison operators

> **In simple words:** Comparisons are yes/no questions: is my mark at least 33? Is this number equal to zero? The answer is True or False.

*Video: compare (see videos.md, or play it on the web page)*

| Operator | Question | Example |
|---|---|---|
| == | equal? | 5 == 5 is True |
| != | not equal? | 5 != 3 is True |
| < | less than? | 3 < 5 is True |
| <= | less than or equal? | 5 <= 5 is True |
| > | greater than? | 3 > 5 is False |
| >= | greater than or equal? | 72 >= 33 is True |

Join questions with **and** (both true), **or** (at least one true) and **not**. Remember: `=` stores a value, `==` compares.

### 8. Decisions: if, else, elif and match

> **In simple words:** if is a fork in the road: if it is raining, take an umbrella; else, take a cap. elif adds more roads; match picks a road by name.

*Video: ifelse (see videos.md, or play it on the web page)*

```c
mark = int(input("Enter your mark: "))
if mark >= 33:
    print("You have passed")
else:
    print("You have failed")
```

- The condition ends with a **colon**. The lines that belong to it are **indented** (4 spaces); indentation is how Python knows where the block ends.
- **elif** (else if) checks more conditions in order, for example grades A+, A, A−…; the first true one runs and the rest are skipped.
- **match … case** (Python 3.10+) chooses a block by value; `case _:` is the default when nothing else matches.

### 9. Repeating with a for loop

> **In simple words:** A for loop is a teacher calling the roll: 'roll 1, roll 2, roll 3…' The same action is done once for each number in the list.

*Video: forloop (see videos.md, or play it on the web page)*

```c
for i in range(1, 6):
    print(i, "ICT")
```

- Use **for** when you know how many times to repeat.
- `range(start, stop, step)` gives numbers from start up to **but not including** stop: range(1, 6) is 1, 2, 3, 4, 5. range(1, 21, 2) is 1, 3, 5 … 19. range(5, 0, −1) counts down 5, 4, 3, 2, 1.
- `print(x, end=" ")` keeps printing on the same line.
- A loop inside a loop is a **nested loop**: the inner loop finishes completely for every turn of the outer loop (useful for patterns and tables).

### 10. Repeating with a while loop

> **In simple words:** A while loop is 'keep stirring while the milk is not boiling': it repeats as long as the condition stays true, and stops the moment it becomes false.

*Video: whileloop (see videos.md, or play it on the web page)*

```c
total = 0
count = 1
while count <= 100:
    total = total + count
    count = count + 1
print("The sum is", total)   # 5050
```

- The condition is checked before every turn. Something inside the loop must change it (here, count grows), or the loop never ends: an **infinite loop**.
- Use while when you do not know in advance how many turns are needed.

### 11. break and continue

> **In simple words:** continue is skipping one song on a playlist and going to the next. break is switching the music off altogether.

*Video: breakcont (see videos.md, or play it on the web page)*

- **continue** skips the rest of this turn and jumps to the next turn of the loop.
- **break** leaves the loop at once, like pressing the brakes; the program continues after the loop.

```c
for num in range(1, 11):
    if num == 4:
        continue        # 4 is skipped
    print(num, end=" ")
# 1 2 3 5 6 7 8 9 10

for i in range(0, 10):
    if i == 5:
        break           # stop at 5
    print(i, end=" ")
# 0 1 2 3 4
```
