# Problem Solving through Programming: lesson video scripts

Each topic on the web page starts with a short interactive video. These are the words of every scene, so the lesson can also be told in class without a screen. Questions marked **Your turn** stop the video until the student answers.

## 1. Programming languages and translators

1. A computer understands only 0 and 1, like a guest who speaks only one language. Writing everything in 0s and 1s would be very hard for us.
2. So we write in a **programming language** like Python, and a **translator** turns it into **machine code**, the 0s and 1s.
3. A **compiler** is like translating a whole book before anyone reads it. An **interpreter** translates one sentence at a time, as the speaker talks. Python uses an interpreter.
   - **Your turn:** Which translator works one line at a time? (Compiler / Interpreter). Answer: **Interpreter**. It stops at the first line with an error.

## 2. Your first Python program

1. Install Python and an easy editor called **Thonny**. You write code at the top and see the result in the **Shell** below.
2. Type **print("Hello, World!")** and press Run. print() is how the program **speaks**.
3. Text inside quotes is called a **string**. Bangla works too: print("আমি বাংলাদেশকে ভালোবাসি").
   - **Your turn:** Which function shows text on the screen? (print() / show() / printf()). Answer: **print()**. print() with the text inside the brackets.

## 3. Variables: labelled jars

1. A **variable** is a labelled jar. **age = 15** puts 15 into the jar labelled age. Here = means 'store', not 'equals'.
2. Store something new and the old value is thrown out: after **age = 16**, the jar holds 16.
3. Name rules: one word (use _ for spaces), start with a letter or _, no symbols like $ or @, not a keyword like **for**, and never a built-in name like **print**. And Mark and mark are different jars!
   - **Your turn:** Which is a valid variable name? (9abc / National_ID / $variable). Answer: **National_ID**. It starts with a letter and has no symbols except _.

## 4. Data types: different jars for different things

1. Python keeps different kinds of data: **int** for whole numbers, **float** for numbers with a point, **str** for text, and **bool** for True or False.
2. **type()** tells you which kind it is: type(73.07) says float.
3. **Type casting** pours data into a different jar. int(2.8) gives 2: it cuts off the decimal, it does not round. int("12") turns text into the number 12.
   - **Your turn:** What is int(2.8)? (3 / 2 / 2.8). Answer: **2**. int() cuts off the part after the point.

## 5. input(): the program listens

1. print() makes the program speak; **input()** makes it listen. It shows a question, waits for you to type, and keeps your answer.
2. But input() always gives **text**. Typing 5 and 3 and adding them gives '53', two pieces of text stuck together!
3. So for numbers, convert first: **int(input(...))**. Now 5 + 3 really is 8.
   - **Your turn:** What type does input() always give? (int / str (text) / float). Answer: **str (text)**. Use int() or float() to turn it into a number.

## 6. Arithmetic: Python as a calculator

1. Python can calculate: **+** add, **−** subtract, ***** multiply, **/** divide. With a = 17 and b = 5: 22, 12, 85 and 3.4.
2. **%** gives the remainder. Put 17 eggs in boxes of 5: three full boxes, and **2 left over**. So 17 % 5 = 2.
3. % is handy: a number is **even** when num % 2 == 0. And ****** means power: 5 ** 2 = 25.
   - **Your turn:** What is 17 % 5? (3 / 2 / 3.4). Answer: **2**. 17 = 5 × 3 + 2; the remainder is 2.

## 7. Comparisons: yes-or-no questions

1. A comparison asks a question whose answer is **True** or **False**. Is 72 greater than or equal to 33? **72 >= 33** is True.
2. The six questions: **==** equal, **!=** not equal, **&lt;** less, **&lt;=** less or equal, **&gt;** greater, **&gt;=** greater or equal.
3. Careful: a single **=** stores a value; a double **==** asks a question. Join questions with **and**, **or** and **not**.
   - **Your turn:** Which operator asks whether two values are equal? (= / ==). Answer: **==**. = stores, == compares.

## 8. Decisions: if, elif and else

1. An **if** is a fork in the road. If the mark is 33 or more, go one way; **else**, go the other.
2. The question line ends with a **colon**, and the lines that belong to it are pushed in with 4 spaces. That indentation is how Python knows what is inside.
3. **elif** adds more roads, checked in order: 80+ is A+, else 70+ is A, and so on. The first true one wins; the rest are skipped. **match** picks a road by an exact value.
   - **Your turn:** What must end the line 'if mark >= 33'? (a colon : / a semicolon ; / nothing). Answer: **a colon :**. Then the next lines are indented.

## 9. for loops: calling the roll

1. A teacher calls the roll: 'one, two, three…' doing the same thing for each number. A **for** loop does the same.
2. First turn: i is 1. The loop body runs: print(i, "ICT").
3. Then 2, 3, 4, 5… **range(1, 6)** stops **before** 6, so there are exactly 5 turns.
4. range can jump: **range(1, 21, 2)** gives 1, 3, 5 … 19, the odd numbers. A loop inside a loop, a **nested loop**, can print patterns and tables.
   - **Your turn:** How many times does 'for i in range(1, 6)' run? (5 / 6 / 1). Answer: **5**. 1, 2, 3, 4, 5: six is not included.

## 10. while loops: keep going while it is true

1. 'Keep stirring **while** the milk is not boiling.' A while loop repeats as long as its condition is True, and stops the moment it turns False.
2. Here we add 1 + 2 + 3 + … The counter grows by 1 each turn. When it reaches 101, the question is False and the loop stops: the sum is **5050**.
3. Warning: if nothing inside the loop changes the condition, it never becomes False. That is an **infinite loop**: press Stop.
   - **Your turn:** When does a while loop stop? (After 10 turns / When its condition becomes False / Never). Answer: **When its condition becomes False**. It checks the condition before every turn.

## 11. continue and break

1. Think of a playlist. **continue** skips one song and goes on to the next. Here, when num is 4, the rest of that turn is skipped.
2. **break** switches the music off altogether. When i reaches 5, the loop ends at once and the program moves on after the loop.
   - **Your turn:** Which statement leaves the loop completely? (continue / break). Answer: **break**. continue only skips the current turn.
