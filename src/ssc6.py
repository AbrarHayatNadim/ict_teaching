CH = dict(
    slug="ssc-6", level="SSC", num=6, repo="ssc/ch6", pages="115&ndash;142",
    title="Problem Solving through Programming",
    tagline="How computers understand instructions, and how to solve everyday problems in Python with variables, data types, input, operators, decisions (if, elif, match) and loops (for, while, break, continue).",
    extra_js=["pyexamples.js", "demos.js"],
    repo_files=[("code/", "19 Python programs used on the page, each tested; run with python3 file.py")],
    topics=[
        dict(id="t-lang", video="lang", title="Problem solving and programming languages",
             simple="A computer only understands 0 and 1, like a person who speaks only one language. A programming language is a language both we and a translator understand, and the translator turns it into 0s and 1s.",
             notes="""<ul><li><b>Problem solving</b> means understanding the problem, thinking of ways to solve it, choosing the best one and carrying it out. A program is a list of exact steps for the computer.</li>
        <li><b>Machine code</b> (machine language) is made only of 0s and 1s; it is the only thing a processor understands directly.</li>
        <li><b>Programming languages</b> such as C, C++, Java and Python let us write instructions in words and symbols. A <b>translator</b> converts them into machine code.</li>
        <li><b>Compiler</b>: translates the <i>whole</i> program at once; if there is any error, nothing runs until it is fixed.</li>
        <li><b>Interpreter</b>: translates and runs <i>one line at a time</i>, and stops at the first line with an error. Python uses an interpreter.</li>
        <li>All languages share the same basic ideas; once you learn one, others are easier. Python is a good first language: its rules are simple, and it is used for web development, data science and automation.</li></ul>"""),
        dict(id="t-start", video="start", title="Starting with Python: print()",
             simple="print() is how a program speaks: whatever you put inside the brackets appears on the screen.",
             notes="""<ol><li>Download Python from <b>python.org/downloads</b> and install it (tick &ldquo;Add python.exe to PATH&rdquo;).</li>
        <li>Install an easy editor, <b>Thonny</b> (thonny.org). Write code in the top part, press <b>Run</b> (the green button), and the output appears in the <b>Shell</b> at the bottom. Save the file with a name ending in <code>.py</code>.</li></ol>
      <pre class="code">print("Hello, World!")
print("আমি বাংলাদেশকে ভালোবাসি")</pre>
      <p>Text (a <b>string</b>) goes inside quotes, single or double. Bangla works too.</p>"""),
        dict(id="t-var", video="var", title="Variables and their names",
             simple="A variable is a labelled jar in the kitchen. The label is its name, and whatever is inside is its value. You can empty the jar and fill it with something new.",
             notes="""<ul><li>A <b>variable</b> stores a value in memory under a name. <code>age = 15</code> puts 15 into the variable <i>age</i>. The <b>=</b> sign means <b>assign</b> (store), not &ldquo;equals&rdquo; as in maths.</li>
        <li>Giving a new value replaces the old one: after <code>age = 15</code> then <code>age = 16</code>, age holds 16.</li></ul>
      <table class="tt"><tr><th>Rule</th><th>Wrong</th><th>Right</th></tr>
      <tr><td>One word: no spaces (use _ instead)</td><td>my variable</td><td>my_variable</td></tr>
      <tr><td>Must start with a letter or _</td><td>9abc</td><td>abc9, _total</td></tr>
      <tr><td>No symbols such as @ $ % ! .</td><td>$price, z!yan</td><td>price, zyan</td></tr>
      <tr><td>Not a keyword (if, for, True&hellip;); also avoid built-in names such as print</td><td>for, print</td><td>for_count, my_print</td></tr>
      <tr><td>Case-sensitive</td><td colspan="2"><code>Mark</code> and <code>mark</code> are two different variables</td></tr></table>
      <p>Python 3.10 has 35 <b>keywords</b>, such as False, True, None, and, or, not, if, elif, else, for, while, break, continue, def, return and import.</p>"""),
        dict(id="t-types", video="types", title="Data types and type casting",
             simple="Different jars for different things: one for whole eggs (int), one for milk measured in litres (float), one for words (str), and a switch that is only on or off (bool).",
             notes="""<table class="tt"><tr><th>Type</th><th>Holds</th><th>Example</th></tr>
      <tr><td>int</td><td>whole numbers</td><td><code>roll = 5</code></td></tr>
      <tr><td>float</td><td>numbers with a decimal point</td><td><code>height = 1.52</code></td></tr>
      <tr><td>str</td><td>text, inside quotes</td><td><code>name = 'Rina'</code></td></tr>
      <tr><td>bool</td><td>True or False only</td><td><code>passed = True</code></td></tr></table>
      <ul><li><code>type(x)</code> tells you the type of x: <code>type(73.07)</code> gives &lt;class 'float'&gt;.</li>
        <li><b>Type casting</b> changes the type: <code>int(2.8)</code> &rarr; 2 (the decimal part is cut, not rounded); <code>float(3)</code> &rarr; 3.0; <code>str(45)</code> &rarr; '45'; <code>int("12")</code> &rarr; 12.</li></ul>"""),
        dict(id="t-input", video="input", title="Taking input",
             simple="input() is how a program listens: it waits for you to type something and press Enter.",
             notes="""<ul><li><code>name = input("Your name: ")</code> shows the message, waits, and stores what you type.</li>
        <li>input() always gives a <b>string</b>, even if you type 25. To do arithmetic, convert it: <code>age = int(input("Age: "))</code> or <code>float(input(...))</code>.</li>
        <li>print() can show several things separated by commas: <code>print("This is your number:", num)</code>. Text goes in quotes; variable names do not.</li></ul>"""),
        dict(id="t-arith", video="arith", title="Arithmetic operators",
             simple="Python is a calculator: + adds, - subtracts, * multiplies, / divides, and % tells you what is left over, like the eggs left after filling egg boxes.",
             notes="""<table class="tt"><tr><th>Operator</th><th>Meaning</th><th>Example (a = 17, b = 5)</th></tr>
      <tr><td>+</td><td>add</td><td>a + b = 22</td></tr><tr><td>&minus;</td><td>subtract</td><td>a &minus; b = 12</td></tr>
      <tr><td>*</td><td>multiply</td><td>a * b = 85</td></tr><tr><td>/</td><td>divide (always a float)</td><td>a / b = 3.4</td></tr>
      <tr><td>%</td><td>remainder (modulus)</td><td>a % b = 2</td></tr>
      <tr><td>//</td><td>whole-number division</td><td>a // b = 3</td></tr><tr><td>**</td><td>power</td><td>b ** 2 = 25</td></tr></table>"""),
        dict(id="t-compare", video="compare", title="Comparison operators",
             simple="Comparisons are yes/no questions: is my mark at least 33? Is this number equal to zero? The answer is True or False.",
             notes="""<table class="tt"><tr><th>Operator</th><th>Question</th><th>Example</th></tr>
      <tr><td>==</td><td>equal?</td><td>5 == 5 is True</td></tr><tr><td>!=</td><td>not equal?</td><td>5 != 3 is True</td></tr>
      <tr><td>&lt;</td><td>less than?</td><td>3 &lt; 5 is True</td></tr><tr><td>&lt;=</td><td>less than or equal?</td><td>5 &lt;= 5 is True</td></tr>
      <tr><td>&gt;</td><td>greater than?</td><td>3 &gt; 5 is False</td></tr><tr><td>&gt;=</td><td>greater than or equal?</td><td>72 &gt;= 33 is True</td></tr></table>
      <p>Join questions with <b>and</b> (both true), <b>or</b> (at least one true) and <b>not</b>. Remember: <code>=</code> stores a value, <code>==</code> compares.</p>"""),
        dict(id="t-if", video="ifelse", title="Decisions: if, else, elif and match",
             simple="if is a fork in the road: if it is raining, take an umbrella; else, take a cap. elif adds more roads; match picks a road by name.",
             notes="""<pre class="code">mark = int(input("Enter your mark: "))
if mark >= 33:
    print("You have passed")
else:
    print("You have failed")</pre>
      <ul><li>The condition ends with a <b>colon</b>. The lines that belong to it are <b>indented</b> (4 spaces); indentation is how Python knows where the block ends.</li>
        <li><b>elif</b> (else if) checks more conditions in order, for example grades A+, A, A&minus;&hellip;; the first true one runs and the rest are skipped.</li>
        <li><b>match &hellip; case</b> (Python 3.10+) chooses a block by value; <code>case _:</code> is the default when nothing else matches.</li></ul>"""),
        dict(id="t-for", video="forloop", title="Repeating with a for loop",
             simple="A for loop is a teacher calling the roll: 'roll 1, roll 2, roll 3…' The same action is done once for each number in the list.",
             notes="""<pre class="code">for i in range(1, 6):
    print(i, "ICT")</pre>
      <ul><li>Use <b>for</b> when you know how many times to repeat.</li>
        <li><code>range(start, stop, step)</code> gives numbers from start up to <b>but not including</b> stop: range(1, 6) is 1, 2, 3, 4, 5. range(1, 21, 2) is 1, 3, 5 &hellip; 19. range(5, 0, &minus;1) counts down 5, 4, 3, 2, 1.</li>
        <li><code>print(x, end=" ")</code> keeps printing on the same line.</li>
        <li>A loop inside a loop is a <b>nested loop</b>: the inner loop finishes completely for every turn of the outer loop (useful for patterns and tables).</li></ul>"""),
        dict(id="t-while", video="whileloop", title="Repeating with a while loop",
             simple="A while loop is 'keep stirring while the milk is not boiling': it repeats as long as the condition stays true, and stops the moment it becomes false.",
             notes="""<pre class="code">total = 0
count = 1
while count <= 100:
    total = total + count
    count = count + 1
print("The sum is", total)   # 5050</pre>
      <ul><li>The condition is checked before every turn. Something inside the loop must change it (here, count grows), or the loop never ends: an <b>infinite loop</b>.</li>
        <li>Use while when you do not know in advance how many turns are needed.</li></ul>"""),
        dict(id="t-break", video="breakcont", title="break and continue",
             simple="continue is skipping one song on a playlist and going to the next. break is switching the music off altogether.",
             notes="""<ul><li><b>continue</b> skips the rest of this turn and jumps to the next turn of the loop.</li>
        <li><b>break</b> leaves the loop at once, like pressing the brakes; the program continues after the loop.</li></ul>
      <pre class="code">for num in range(1, 11):
    if num == 4:
        continue        # 4 is skipped
    print(num, end=" ")
# 1 2 3 5 6 7 8 9 10

for i in range(0, 10):
    if i == 5:
        break           # stop at 5
    print(i, end=" ")
# 0 1 2 3 4</pre>"""),
    ],
    demos="""      <div class="demo">
        <h3>Run Python here</h3>
        <p class="note">Choose a program or write your own, then press Run. The first run downloads Python into your browser (about 10 MB, once). If a program asks for input, a box will pop up.</p>
        <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px"><select id="pySel" style="font:600 15px Inter,sans-serif;padding:7px;border-radius:8px;max-width:100%"></select>
          <button class="btn" id="pyRun">Run</button><button class="btn ghost" id="pyReset">Reset code</button></div>
        <textarea id="pyCode" spellcheck="false" style="width:100%;min-height:220px;box-sizing:border-box;font:15px/1.5 Consolas,Menlo,monospace;padding:12px;border-radius:8px;border:1.5px solid #c9d3df;background:#0f1b2a;color:#e8f1f8;tab-size:4"></textarea>
        <div class="out" id="pyOut" style="white-space:pre-wrap;font-family:Consolas,Menlo,monospace;min-height:60px">Output appears here.</div>
      </div>
      <div class="demo">
        <h3>range() explorer</h3>
        <p class="note">Change start, stop and step to see which numbers a for loop will use.</p>
        <label>start <input type="number" id="rgA" value="1" style="width:70px"></label>
        <label style="margin-left:10px">stop <input type="number" id="rgB" value="11" style="width:70px"></label>
        <label style="margin-left:10px">step <input type="number" id="rgC" value="2" style="width:70px"></label>
        <div class="out" id="rgOut"></div>
      </div>""",
    code="""      <p>All 19 programs used on this page are on GitHub, each tested with Python 3. A few of the most important:</p>
      <h3>Pass or fail</h3>
      <pre class="code">mark = int(input("Enter your mark: "))
if mark >= 33:
    print("You have passed")
else:
    print("You have failed")</pre>
      <h3>Leap year</h3>
      <pre class="code">year = int(input("Enter a year: "))
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")</pre>
      <h3>Multiplication table</h3>
      <pre class="code">num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)</pre>
      <p><a class="btn ghost" href="https://github.com/AbrarHayatNadim/ict_teaching/tree/main/ssc/ch6/code">All programs on GitHub</a></p>""",
    examples=[
        ("What is the difference between a compiler and an interpreter?",
         ["A compiler translates the whole program into machine code at once; if there is any error, it does not run.", "An interpreter translates and runs one line at a time and stops at the first error. Python uses an interpreter."]),
        ("Which of these variable names are valid? (i) National_ID (ii) 9abc (iii) $price (iv) print (v) _total",
         ["Valid: National_ID and _total.", "9abc starts with a digit; $price has a symbol. print is the name of Python's built-in function: Python allows it, but using it as a variable breaks print(), so avoid it."]),
        ("What does this print? <code>y = int(2.8)</code> then <code>print(y)</code>",
         ["int() cuts off the decimal part; it does not round.", "Output: <b>2</b>"]),
        ("a = 5, b = 2. What do a % b, a / b and a // b give?",
         ["a % b = 1 (5 divided by 2 leaves 1).", "a / b = 2.5.", "a // b = 2 (whole-number part)."]),
        ("Write a program that reads two numbers and prints their sum.",
         ["<code>num1 = int(input(\"First number: \"))</code>", "<code>num2 = int(input(\"Second number: \"))</code>", "<code>print(\"Sum:\", num1 + num2)</code>", "With 50 and 100 it prints Sum: 150."]),
        ("Write a program to tell whether a number is even or odd.",
         ["<code>num = int(input(\"Enter a number: \"))</code>", "<code>if num % 2 == 0:</code> print even, <code>else:</code> print odd.", "With 67 it prints: 67 is odd."]),
        ("Is 1900 a leap year? Is 2024? Explain with the rule.",
         ["Rule: divisible by 400, or divisible by 4 but not by 100.", "1900 is divisible by 100 but not by 400, so it is <b>not</b> a leap year.", "2024 is divisible by 4 and not by 100, so it <b>is</b> a leap year."]),
        ("How many times does <code>for i in range(1, 6): print('ICT')</code> print ICT?",
         ["range(1, 6) gives 1, 2, 3, 4, 5: five numbers (6 is not included).", "So ICT is printed <b>5 times</b>."]),
        ("Write a program using a while loop to print &ldquo;NCTB&rdquo; three times.",
         ["<code>count = 1</code>", "<code>while count <= 3:</code>", "&nbsp;&nbsp;&nbsp;&nbsp;<code>print(\"NCTB\")</code>", "&nbsp;&nbsp;&nbsp;&nbsp;<code>count = count + 1</code>"]),
        ("Write a program to find the sum of all whole numbers from 1 to 50.",
         ["<code>total = 0</code>", "<code>for i in range(1, 51):</code> &nbsp; <code>total = total + i</code>", "<code>print(total)</code>", "Output: 1275 (check: 50 &times; 51 &divide; 2 = 1275)."]),
    ],
    mcq=[
        ("The role of a translator is&hellip; (i) converting all instructions into machine code at once (ii) converting instructions one by one (iii) converting machine code into Python", ["i and ii", "ii and iii", "i and iii", "i, ii and iii"], "a", "Compilers do (i), interpreters do (ii)."),
        ("Which function displays text on the monitor in Python?", ["printf()", "print()", "print", "println()"], "b", "print() with brackets."),
        ("Which is a valid Python variable name?", ["9abc", "$variable", "print", "National_ID"], "d", "9abc starts with a digit, $variable has a symbol, and print is the built-in function's name, which you should never reuse."),
        ("If y = int(2.8), what does print(y) show?", ["2.8", "2", "28", "3"], "b", "int() cuts off the decimal part."),
        ("a = 5, b = 2, y = a % b. What does print(y) show?", ["1", "2", "3", "2.5"], "a", "% gives the remainder."),
        ("How many times will this print ICT? <code>for i in range(1, 6): print('ICT')</code>", ["1", "5", "6", "3"], "b", "1 to 5: five times."),
        ("Which translator converts one line at a time?", ["Compiler", "Interpreter", "Assembler", "Editor"], "b", "Python uses an interpreter."),
        ("What is the data type of 73.07?", ["int", "float", "str", "bool"], "b", "A number with a decimal point."),
        ("input() always returns a value of type&hellip;", ["int", "float", "str", "bool"], "c", "Convert with int() or float() for arithmetic."),
        ("Which operator checks whether two values are equal?", ["=", "==", "!=", ":="], "b", "= stores a value; == compares."),
        ("What ends an if condition line in Python?", ["a semicolon", "a colon", "a comma", "a full stop"], "b", "if mark >= 33:"),
        ("range(2, 11, 3) gives&hellip;", ["2, 5, 8", "2, 5, 8, 11", "3, 6, 9", "2, 3, 4"], "a", "Start 2, add 3, stop before 11."),
        ("Which statement skips the rest of the current turn of a loop?", ["break", "continue", "pass", "stop"], "b", "break would leave the loop."),
        ("What is printed? <code>for i in range(10):</code> / <code>if i == 3: break</code> / <code>print(i, end=' ')</code>", ["0 1 2", "0 1 2 3", "1 2 3", "3"], "a", "The loop stops before printing 3."),
        ("Python treats Mark and mark as&hellip;", ["the same variable", "two different variables", "an error", "keywords"], "b", "Python is case-sensitive."),
    ],
    short=[
        ("What are a compiler and an interpreter?", "Both are translators that turn a program into machine code. A compiler translates the whole program at once; an interpreter translates and runs it line by line."),
        ("What is machine code?", "Instructions made of 0s and 1s that a processor understands directly."),
        ("Write a Python program using a while loop to display NCTB three times.", "count = 1; while count <= 3: print(\"NCTB\"); count = count + 1 (with the last two lines indented inside the loop)."),
        ("Write a program to calculate the sum of all positive numbers from 1 to 50.", "total = 0; for i in range(1, 51): total = total + i; print(total). It prints 1275."),
        ("What is type casting? Give an example.", "Changing a value from one data type to another, for example int(\"25\") turns the text '25' into the number 25."),
    ],
    creative=[
        ("Mr. Rahman wants a program for his class: it reads a student's marks and prints the letter grade (A+ for 80 or more, A for 70&ndash;79, A&minus; for 60&ndash;69, B for 50&ndash;59, C for 40&ndash;49, D for 33&ndash;39, otherwise F).<br>(a) What is a variable? (b) Why must we write int(input()) for the marks? (c) Write the program. (d) Mr. Rahman says if &hellip; elif is better than many separate if statements here. Explain why.",
         ["(a) A named place in memory that stores a value, which can be changed.", "(b) input() gives text (a string); int() converts it to a number so we can compare it with 80, 70 and so on.",
          "(c) mark = int(input(\"Marks: \")); if mark >= 80: grade = \"A+\"; elif mark >= 70: grade = \"A\"; elif mark >= 60: grade = \"A-\"; elif mark >= 50: grade = \"B\"; elif mark >= 40: grade = \"C\"; elif mark >= 33: grade = \"D\"; else: grade = \"F\"; print(\"Grade:\", grade). (See 09_grade.py.)",
          "(d) With elif, the checks stop at the first true condition, so a mark of 85 gets only A+. With separate ifs, 85 would also satisfy &ge;70, &ge;60&hellip; and the grade would be overwritten (ending as D) unless every condition had both upper and lower limits. elif is shorter, faster and less error-prone."]),
        ("Nadia wants to print the multiplication table of any number, then the sum of 1 to 100, and finally the numbers 1 to 10 without 4.<br>(a) What is a loop? (b) What is the difference between break and continue? (c) Write the program for the multiplication table. (d) Which loop, for or while, suits each of Nadia's three tasks? Justify.",
         ["(a) A statement that repeats a block of code several times.", "(b) break leaves the loop completely; continue skips only the current turn and goes on with the next.",
          "(c) num = int(input(\"Enter a number: \")); for i in range(1, 11): print(num, \"x\", i, \"=\", num * i).",
          "(d) Table: for, because exactly 10 lines are needed. Sum 1&ndash;100: either works; for i in range(1, 101) is shortest, while is fine with a counter. Skipping 4: for with continue when num == 4, because the range is known. While loops are best when the number of turns is not known in advance, such as repeating until the user types 0."]),
    ],
    faq=[
        ("Why does Python care about spaces at the start of a line?", "Indentation shows which lines belong inside an if or a loop. Use 4 spaces (Thonny does it for you after a colon). Mixing tabs and spaces causes errors."),
        ("I typed 5 + 3 at input() and got 53. Why?", "input() gives text. Text + text joins the pieces. Convert first: int(input(...))."),
        ("What is the difference between = and ==?", "= stores a value in a variable (age = 15). == asks whether two values are equal (age == 15) and gives True or False."),
        ("Why does range(1, 10) stop at 9?", "The stop number is never included. To include 10, write range(1, 11)."),
        ("My program never stops. What happened?", "Probably an infinite while loop: the condition never becomes false because the counter is not changing. Press Stop (or Ctrl + C) and add the line that updates the counter."),
        ("What does SyntaxError mean?", "Python could not understand a line: a missing colon, bracket or quote, or a misspelt keyword. The message shows the line number; check just before that point."),
        ("Do I need to install anything to practise?", "Use the Run box on this page, or install Python and Thonny on a computer. On a phone, apps such as Pydroid 3 work too."),
        ("Is Python used in real jobs?", "Yes: websites, data analysis, artificial intelligence, automation and science all use Python widely."),
    ],
)
