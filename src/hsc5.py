import html as _h


def C(code):
    return '<pre class="code">' + _h.escape(code.strip("\n")) + "</pre>"


CH = dict(
    slug="hsc-5", level="HSC", num=5, repo="hsc/ch5", pages="145&ndash;189",
    title="Programming Language",
    tagline="From machine code to C: language levels, translators, algorithms, flowcharts and program design, then C itself: data types, input and output, operators, if and else, loops, arrays, strings and functions.",
    extra_js=["cexamples.js", "demos.js"],
    repo_files=[("code/", "24 C programs used on the page; each compiles with gcc -Wall -Wextra -Werror and was run with the sample input shown")],
    topics=[
        dict(id="t-levels", video="levels", title="Programming languages and their levels",
             simple="Talking to a computer in 0s and 1s is like talking to someone in Morse code. Over the years we invented friendlier languages, closer and closer to English, and translators do the rest.",
             notes="""<table class="tt"><tr><th>Level</th><th>What it is</th><th>Example</th></tr>
      <tr><td>Machine language</td><td>Only 0s and 1s; the processor runs it directly; very hard for people.</td><td>10110000 01100001</td></tr>
      <tr><td>Assembly language</td><td>Short English words (mnemonics) such as MOV, ADD; needs an <b>assembler</b>.</td><td>MOV A, 5</td></tr>
      <tr><td>Mid-level</td><td>Works close to hardware but is readable; used for operating systems and apps.</td><td>C</td></tr>
      <tr><td>High-level</td><td>Close to English; easy to learn and portable.</td><td>Fortran, COBOL, C++, Java, Python</td></tr>
      <tr><td>4th generation (4GL)</td><td>Very close to human language; say <i>what</i> you want, not how.</td><td>SQL</td></tr></table>
      <p>A few dates from the textbook: Fortran 1954&ndash;57; C 1972 (Dennis Ritchie, Bell Labs); C++ 1983 (Bjarne Stroustrup, adds classes); Python 1991 (Guido van Rossum); Java 1995 (Sun Microsystems, &ldquo;write once, run anywhere&rdquo;). Ada Lovelace is honoured as the first programmer.</p>"""),
        dict(id="t-trans", video="trans", title="Translator programs",
             simple="A translator turns our language into the computer's 0s and 1s. A compiler translates the whole book before anyone reads it; an interpreter translates line by line as the speaker talks.",
             notes="""<ul><li><b>Assembler</b>: converts assembly language to machine code.</li>
        <li><b>Compiler</b>: checks the whole program for syntax errors and, if there are none, converts all of it to machine code at once (an <b>.exe</b> file on Windows). Finding errors is harder, but the finished program runs fast. C uses a compiler.</li>
        <li><b>Interpreter</b>: translates and runs one statement at a time, stopping at the first error. Easier to find mistakes, but slower to run. Python uses an interpreter.</li></ul>"""),
        dict(id="t-steps", video="steps", title="Program structure and the steps of developing a program",
             simple="Before cooking, you plan the dish and write the recipe. Programmers do the same: understand the problem, write the steps (algorithm), draw them (flowchart), then code, test and serve.",
             notes="""<ul><li>A good <b>program structure</b> is readable, follows conventions and has clear parts; a bad one is tangled and hard to change.</li>
        <li><b>Steps</b>: (1) understand the problem in detail; (2) make an algorithm and flowchart; (3) write the code; (4) test and <b>debug</b> (find and fix mistakes, using test cases); (5) release, with a user manual.</li>
        <li><b>Program design models</b> organise big projects. In the <b>waterfall model</b> the work flows one stage at a time: requirement analysis &rarr; design &rarr; coding &rarr; testing &rarr; deployment &rarr; maintenance. Others: prototype, spiral, V-model.</li></ul>"""),
        dict(id="t-algo", video="algo", title="Algorithms and flowcharts",
             simple="An algorithm is a recipe written in numbered steps. A flowchart is the same recipe drawn as boxes and arrows, so you can see the path at a glance.",
             notes="""<p>Example algorithm: a student going to college.</p>
      <ol><li>Is the bicycle working? If yes, go to step 4.</li><li>Collect rickshaw fare from parents.</li><li>Get on a rickshaw and start for college; go to step 5.</li><li>Get on the bicycle and start for college.</li><li>You have reached college.</li></ol>
      <table class="tt"><tr><th>Symbol</th><th>Meaning</th></tr>
      <tr><td>Oval</td><td>Start / End</td></tr><tr><td>Parallelogram</td><td>Input / Output</td></tr>
      <tr><td>Rectangle</td><td>Process (a calculation or action)</td></tr><tr><td>Diamond</td><td>Decision (yes/no)</td></tr>
      <tr><td>Circle</td><td>Connector (joins flows)</td></tr><tr><td>Arrows</td><td>Direction of flow</td></tr></table>"""),
        dict(id="t-cbasic", video="cbasic", title="Your first C program",
             simple="Every C program is a house with one front door called main(). The computer always walks in through main and follows the instructions inside, top to bottom.",
             notes="""<p>To write C, install a compiler or an <b>IDE</b> such as Code::Blocks (free), Dev-C++ or VS Code. Save files with the <b>.c</b> extension.</p>""" + C("""#include <stdio.h>

int main()
{
    printf("Hello World!\\n");
    return 0;
}""") + """<ul><li><code>#include &lt;stdio.h&gt;</code> brings in the <b>header file</b> that defines input/output functions such as printf and scanf.</li>
        <li>Execution starts at <b>main()</b>; its body is between <b>{</b> and <b>}</b>. A program has only one main.</li>
        <li><b>printf()</b> prints text; <code>\\n</code> starts a new line. Every statement ends with a <b>semicolon</b>.</li>
        <li><code>return 0;</code> ends main and tells the system the program finished normally.</li>
        <li><b>Comments</b>: <code>// one line</code> or <code>/* several lines */</code>; the compiler ignores them.</li></ul>"""),
        dict(id="t-types", video="ctypes", title="Data types, variables and keywords",
             simple="Variables are labelled jars, and the data type says what kind of jar: a small one for a single letter (char), one for whole numbers (int), and bigger ones for numbers with a point (float, double).",
             notes="""<table class="tt"><tr><th>Type</th><th>Holds</th><th>Size (typical)</th><th>Format specifier</th></tr>
      <tr><td>char</td><td>one character: 'A', '9', '!'</td><td>1 byte (256 values)</td><td>%c</td></tr>
      <tr><td>int</td><td>whole numbers, about &minus;2,147,483,648 to 2,147,483,647</td><td>4 bytes</td><td>%d</td></tr>
      <tr><td>float</td><td>numbers with a fraction</td><td>4 bytes</td><td>%f</td></tr>
      <tr><td>double</td><td>fractions with more range and precision</td><td>8 bytes</td><td>%lf</td></tr></table>
      <ul><li><code>ch = 'x';</code> is an <b>assignment</b>. Character values go in single quotes.</li>
        <li><b>Variable names</b>: letters, digits and _ (the textbook also mentions $); must not start with a digit; no spaces; case-sensitive (AAA, AaA and aaa are different); not a keyword. Right: age, final_result, student_1_marks. Wrong: 0student, final result, greetings!, my,name.</li>
        <li>C has 32 <b>keywords</b> you cannot use as names, for example int, float, char, if, else, for, while, do, return, break, continue, switch, void.</li></ul>"""),
        dict(id="t-io", video="io", title="Operators, expressions, input and output",
             simple="printf is the program's mouth and scanf its ears. The & sign in scanf gives the address of the jar, so scanf knows where to put what you type.",
             notes="""<ul><li>Arithmetic: <b>+ &minus; * /</b> and <b>%</b> (remainder). With two ints, / drops the fraction: 12 / 5 = 2. Use 12.0 / 5 for 2.4.</li>
        <li><code>result = number1 + number2;</code>: number1 + number2 is an <b>expression</b>; the whole line is a <b>statement</b>.</li>
        <li>Shortcuts: <code>a += b</code> means a = a + b; <code>i++</code> means i = i + 1.</li>
        <li><b>Input</b>: <code>scanf("%d %d", &amp;n1, &amp;n2);</code> reads two integers. Note the <b>&amp;</b> before each variable.</li></ul>""" + C("""double C, F;
scanf("%lf", &C);
F = 1.8 * C + 32;
printf("%lf\\n", F);""")),
        dict(id="t-if", video="cif", title="Conditions: if, else and logical operators",
             simple="if is a guard at a gate: 'If you have a ticket, come in; else, wait outside.' && means both conditions must be true; || means at least one.",
             notes="""<ul><li>Relational operators: <b>==</b> equal, <b>!=</b> not equal, <b>&gt; &gt;= &lt; &lt;=</b>. They give true (1) or false (0).</li>
        <li><code>if (condition) { ... } else { ... }</code>; an <b>else-if chain</b> checks several conditions in order and runs only the first true block.</li>
        <li>Logical operators: <b>&amp;&amp;</b> (and: both true), <b>||</b> (or: at least one true), <b>!</b> (not: reverses).</li></ul>
      <table class="tt"><tr><th>A</th><th>B</th><th>A &amp;&amp; B</th><th>A || B</th><th>!A</th></tr>
      <tr><td>T</td><td>T</td><td>T</td><td>T</td><td>F</td></tr><tr><td>T</td><td>F</td><td>F</td><td>T</td><td>F</td></tr>
      <tr><td>F</td><td>T</td><td>F</td><td>T</td><td>T</td></tr><tr><td>F</td><td>F</td><td>F</td><td>F</td><td>T</td></tr></table>"""),
        dict(id="t-loop", video="cloop", title="Loops: while, do-while and for",
             simple="A loop is skipping rope: keep jumping while the count is less than 100. while checks before each jump; do-while jumps once first and then checks.",
             notes="""<ul><li><b>while (condition) { ... }</b>: checks first; may run zero times.</li>
        <li><b>do { ... } while (condition);</b>: runs the body at least once (exit-controlled loop); note the semicolon at the end.</li>
        <li><b>for (initialisation; condition; increment) { ... }</b>: all the counter control in one line; best when the number of turns is known.</li>
        <li><b>continue</b> skips the rest of the current turn; <b>break</b> leaves the loop. A loop inside a loop is a <b>nested loop</b>.</li></ul>""" + C("""int n, sum = 0;
for (n = 1; n <= 100; n = n + 1)
    sum = sum + n;
printf("Result: %d\\n", sum);   /* 5050 */""")),
        dict(id="t-array", video="carray", title="Arrays",
             simple="An array is a row of numbered lockers, all the same size. The first locker is number 0, so in a row of 5 the last is number 4.",
             notes="""<ul><li><code>int marks[5];</code> declares 5 integers of the same type under one name. Elements are <code>marks[0]</code> to <code>marks[4]</code>: the <b>index</b> starts at 0, so the last is n&minus;1.</li>
        <li>Shortcut: <code>int marks[] = {87, 82, 76, 85, 88};</code> (the compiler counts the elements).</li>
        <li>Loops process arrays: <code>for (i = 0; i &lt; 5; i++) scanf("%d", &amp;marks[i]);</code></li>
        <li>A local variable starts with a <b>garbage value</b>, so set <code>sum = 0</code> before adding.</li>
        <li><b>Swapping</b> needs a third variable: temp = a; a = b; b = temp; (like pouring ice-cream through a third bowl). Reversing an array swaps the first with the last, the second with the second-last, and so on.</li>
        <li><b>Linear search</b>: check each element in turn until the key is found (then break) or the end is reached.</li></ul>"""),
        dict(id="t-string", video="cstring", title="Strings",
             simple="A string is a row of character lockers, and the last locker always holds an invisible full stop, '\\0', that says 'the word ends here'.",
             notes="""<ul><li>C has no separate string type: a string is a <b>char array</b>, ending with the <b>null character '\\0'</b>. So <code>char name[80];</code> can hold 79 letters.</li>
        <li><code>scanf("%s", name);</code> reads a word (no &amp; needed for arrays; it stops at a space). <code>printf("%s", name);</code> prints it.</li>
        <li>&ldquo;Bangla&rdquo; is stored as 'B','a','n','g','l','a','\\0' at indexes 0&ndash;6.</li>
        <li>Length by loop: count until name[i] == '\\0'. Library: <b>strlen(name)</b> and <b>strcmp(s1, s2)</b> (0 if equal, positive if s1 comes later in dictionary order, negative if earlier) from <code>&lt;string.h&gt;</code>.</li></ul>"""),
        dict(id="t-func", video="cfunc", title="Functions",
             simple="A function is a machine you build once: put something in, get something out, and use it as often as you like without rebuilding it. printf is a function someone else built for you.",
             notes="""<ul><li>A <b>function</b> is a named block of code that does one job; you can call it many times.</li>
        <li><b>Library functions</b> come with C in header files: printf/scanf (stdio.h), sqrt and pow (math.h: compile with -lm), strlen and strcmp (string.h).</li>
        <li>To use a function, know what it does, what it takes (<b>parameters/arguments</b>) and what it returns. <code>double sqrt(double arg)</code> takes a double and returns a double. A function that returns nothing has type <b>void</b>.</li>
        <li><b>User-defined</b> function: declare a <b>prototype</b> before main, call it, and write the definition after main.</li></ul>""" + C("""float celsius_to_fahrenheit(float celsius);   /* prototype */

int main()
{
    float c;
    scanf("%f", &c);
    printf("%.1f\\n", celsius_to_fahrenheit(c));
    return 0;
}

float celsius_to_fahrenheit(float celsius)
{
    return (celsius * 9 / 5) + 32;
}""")),
    ],
    demos="""      <div class="demo">
        <h3>Step through a C program</h3>
        <p class="note">Pick a program and press &ldquo;Next step&rdquo;. The highlighted line is the one running, and the table shows every variable's value at that moment.</p>
        <div class="btns" style="margin-bottom:8px"><select id="trSel" style="font:600 15px Inter,sans-serif;padding:7px;border-radius:8px"></select>
          <button class="btn" id="trNext">Next step</button><button class="btn ghost" id="trPrev">Back</button><button class="btn ghost" id="trReset">Restart</button></div>
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:10px">
          <pre id="trCode" class="code" style="margin:0;min-height:260px"></pre>
          <div><div class="out" id="trVars" style="min-height:120px"></div><div class="out" id="trOut" style="white-space:pre-wrap;font-family:Consolas,monospace;margin-top:8px">Output:</div></div>
        </div>
      </div>
      <div class="demo">
        <h3>24 C programs with their real output</h3>
        <p class="note">Every program below was compiled and run; the output shown (with the sample input typed) is exactly what it printed.</p>
        <select id="cxSel" style="font:600 15px Inter,sans-serif;padding:7px;border-radius:8px;max-width:100%"></select>
        <pre id="cxCode" class="code" style="margin-top:8px"></pre>
        <div class="out" id="cxOut" style="white-space:pre-wrap;font-family:Consolas,monospace"></div>
      </div>""",
    code="""      <p>All 24 programs are on GitHub. Compile and run one with:</p>
      <pre class="code">gcc 23_gcd.c -o gcd -lm
./gcd</pre>
      <p>In Code::Blocks or Dev-C++, open the file and press Build and Run (F9 or F10).</p>
      <p><a class="btn ghost" href="https://github.com/AbrarHayatNadim/ict_teaching/tree/main/hsc/ch5/code">All C programs on GitHub</a></p>""",
    examples=[
        ("What are the differences between a compiler and an interpreter?",
         ["A compiler translates the whole program at once and produces an executable; an interpreter translates and runs one line at a time.", "A compiled program runs faster; an interpreter makes errors easier to find, because it stops at the exact line.", "C uses a compiler; Python uses an interpreter."]),
        ("Write an algorithm and describe a flowchart to convert Celsius to Fahrenheit.",
         ["Algorithm: 1. Start. 2. Input C. 3. F = 1.8 &times; C + 32. 4. Print F. 5. End.", "Flowchart: oval (Start) &rarr; parallelogram (input C) &rarr; rectangle (F = 1.8 * C + 32) &rarr; parallelogram (print F) &rarr; oval (End)."]),
        ("What does this print? <code>int a = 12, b = 5; printf(\"%d %d\", a / b, a % b);</code>",
         ["a / b with two ints drops the fraction: 2.", "a % b is the remainder: 2.", "Output: <b>2 2</b>"]),
        ("Write a program that reads marks and prints the grade (A+ for 80+, A for 70+, &hellip; F below 33).",
         ["Use an else-if chain from the highest grade down, so only the first true condition runs.", "See program 07_grade.c in the demo; with input 75 it prints &ldquo;Your grade is A&rdquo;."]),
        ("For the grade program, what is printed for 98, 80, 79, 64, 37, 23 and &minus;20?",
         ["98 &rarr; A+; 80 &rarr; A+; 79 &rarr; A; 64 &rarr; A&minus;; 37 &rarr; D; 23 &rarr; F; &minus;20 &rarr; F.", "Note: &minus;20 is not a valid mark; a better program would first check 0 &le; marks &le; 100."]),
        ("What is the output? <code>int a, s = 0; for (a = 1; a &lt;= 5; a = a + 1) s = s + a; printf(\"%d\", s);</code> What change makes the sum of odd numbers 1+3+5+&hellip;+29?",
         ["s = 1 + 2 + 3 + 4 + 5 = <b>15</b>.", "Start at 1, go to 30, and step by 2: <code>for (a = 1; a &lt;= 30; a = a + 2)</code>, giving 225."]),
        ("Rewrite with a for loop: <code>i = 0; while (i &lt; 5) { printf(\"Hi\\n\"); i = i + 1; }</code>",
         ["<code>for (i = 0; i &lt; 5; i = i + 1) printf(\"Hi\\n\");</code>", "The initialisation, condition and increment move into the for line."]),
        ("An array holds 5, 8, 1, 9, 4, 10. Write the steps to find 4 by linear search.",
         ["Compare index 0 (5) with 4: no. Index 1 (8): no. Index 2 (1): no. Index 3 (9): no.", "Index 4 (4): yes &rarr; found at index 4; stop (break).", "If the loop reaches the end without a match, print 'not found'."]),
        ("Find the GCD of 8 and 3 using Euclid's method, showing the steps.",
         ["(8, 3): 8 % 3 = 2 &rarr; (3, 2).", "3 % 2 = 1 &rarr; (2, 1).", "2 % 1 = 0 &rarr; (1, 0).", "When the second number is 0, the first is the GCD: <b>1</b>. (Try it in the tracer.)"]),
        ("Why is <code>int</code> enough for a roll number but not for Bangladesh's population in some older systems?",
         ["A 4-byte int holds up to about 2.1 billion, which is enough for a roll number and for 170 million people.", "On old 2-byte int systems the limit was 32,767, which would overflow; that is why the size of data types matters."]),
    ],
    mcq=[
        ("What is used in C to store many values of the same type?", ["Function", "Pointer", "Structure", "Array"], "d", "An array holds elements of one type."),
        ("What is the next step after you build an algorithm and a flowchart?", ["Debugging", "Coding", "Problem solving", "Deployment"], "b", "Plan, then code, then test."),
        ("Which is a valid C variable name?", ["Student-name", "Student name", "Studentname", "2student"], "c", "No hyphen, no space, no leading digit."),
        ("int a = 3, b; b = 2*a; What is b?", ["3", "4", "5", "6"], "d", "2 &times; 3 = 6."),
        ("Which format specifier prints a double?", ["%d", "%lf", "%c", "%s"], "b", "%lf for double, %f for float."),
        ("Which language is called mid-level?", ["Machine", "Assembly", "C", "SQL"], "c", "C works close to hardware but is readable."),
        ("SQL is a&hellip;", ["machine language", "assembly language", "4th generation language", "mid-level language"], "c", "You say what you want, not how."),
        ("Execution of a C program starts at&hellip;", ["the first line", "#include", "main()", "return 0"], "c", "main is the entry point."),
        ("What does 17 % 5 give in C?", ["3", "2", "3.4", "85"], "b", "The remainder."),
        ("Which loop runs its body at least once?", ["for", "while", "do-while", "none"], "c", "It checks the condition after the body."),
        ("int a, s = 0; for (a = 1; a &lt;= 5; a = a + 1) s = s + a; What is printed?", ["0", "1", "5", "15"], "d", "1 + 2 + 3 + 4 + 5."),
        ("In int marks[5], the last element is&hellip;", ["marks[5]", "marks[4]", "marks[0]", "marks[6]"], "b", "Indexes run 0 to n&minus;1."),
        ("Every C string ends with&hellip;", ["a space", "'\\n'", "'\\0'", "a semicolon"], "c", "The null character marks the end."),
        ("Which header file contains sqrt() and pow()?", ["stdio.h", "string.h", "math.h", "conio.h"], "c", "Compile with -lm on Linux."),
        ("What does (age &gt;= 18 &amp;&amp; age &lt;= 35) check?", ["age below 18", "age between 18 and 35", "age above 35", "age equal to 18 only"], "b", "&amp;&amp; needs both conditions to be true."),
    ],
    short=[
        ("What is a programming language?", "A set of words, symbols and rules for writing instructions that a computer can carry out after translation."),
        ("What is a compiler?", "A translator that checks a whole high-level program for errors and converts it into machine code at once."),
        ("What is an algorithm?", "A finite list of clear, ordered steps for solving a problem."),
        ("What is the difference between k++ and ++k?", "Both add 1 to k. ++k adds first and then uses the new value; k++ uses the old value and then adds. In b = k++, b gets the old k; in b = ++k, b gets the new k."),
        ("Why is C called case-sensitive?", "C treats capital and small letters as different, so Sum, SUM and sum are three different names, and Main is not main."),
        ("What are reserved keywords?", "Words with a special meaning in C, such as int, if, for, return; they cannot be used as variable or function names."),
    ],
    creative=[
        ("Adnan wants to find the GCD of two numbers but cannot see how. His teacher breaks the problem into small steps, and Adnan understands.<br>(a) What is a programming language? (b) Why do programmers break a problem into smaller steps? (c) Write a C solution for Adnan's problem. (d) Find the GCD of 8 and 3 with your program, showing each step.",
         ["(a) A set of rules and words for writing instructions that a computer can follow after translation.", "(b) Small steps are easier to understand, write, test and debug; this is the idea behind algorithms and flowcharts.",
          "(c) Euclid's method: read a and b; while b is not 0: r = a % b, a = b, b = r; print a. " + C("""while (b != 0) {
    r = a % b;
    a = b;
    b = r;
}
printf("%d\\n", a);"""),
          "(d) (8, 3) &rarr; r = 2 &rarr; (3, 2) &rarr; r = 1 &rarr; (2, 1) &rarr; r = 0 &rarr; (1, 0). b is 0, so GCD = 1."]),
        ("In a college sports day, class 11 students are divided into three groups: roll 1&ndash;30 group A, roll 31&ndash;60 group B, roll 61&ndash;100 group C.<br>(a) What is a program? (b) Explain why C is case-sensitive. (c) Write an algorithm for grouping by roll number. (d) Write a C program for the grouping and explain what you did.",
         ["(a) A set of instructions in a programming language that a computer carries out to do a task.", "(b) C compares names letter by letter, including capitalisation, so Roll and roll are different identifiers; keywords must be written in small letters.",
          "(c) 1. Start. 2. Input roll. 3. If 1 &le; roll &le; 30, print A; else if 31 &le; roll &le; 60, print B; else if 61 &le; roll &le; 100, print C; else print 'invalid'. 4. End.",
          "(d) " + C("""int roll;
scanf("%d", &roll);
if (roll >= 1 && roll <= 30)        printf("Group A\\n");
else if (roll >= 31 && roll <= 60)  printf("Group B\\n");
else if (roll >= 61 && roll <= 100) printf("Group C\\n");
else                                printf("Invalid roll\\n");""") + " The &amp;&amp; operator checks both ends of each range, and the else-if chain stops at the first matching group."]),
        ("Maisha's father has a fever; the thermometer shows 103&deg;F, while the room temperature is 30&deg;C.<br>(a) What is a data type? (b) In what way are interpreters better than compilers? (c) Write a program to convert Fahrenheit to Celsius. (d) &ldquo;For this program a flowchart is enough, not an algorithm.&rdquo; Explain.",
         ["(a) It tells the compiler what kind of value a variable holds and how much memory it needs, such as int, float, double, char.", "(b) An interpreter runs line by line and stops at the exact faulty line, so mistakes are easier to find while learning; no separate compile step is needed.",
          "(c) " + C("""double F, C;
scanf("%lf", &F);
C = (F - 32) * 5 / 9;
printf("%.1lf\\n", C);   /* 103 F -> 39.4 C */"""),
          "(d) The problem is a straight line of steps (input, one formula, output), so a flowchart shows it completely at a glance. Algorithms and flowcharts carry the same information; for longer problems with many decisions, a written algorithm is clearer to prepare first."]),
    ],
    faq=[
        ("Why does my program say \"undefined reference to sqrt\"?", "On Linux, programs that use math.h must be linked with the maths library: gcc file.c -lm."),
        ("Why does scanf need & but not for strings?", "scanf needs the address of the variable. &x gives the address of x. An array's name already is the address of its first element, so name needs no &."),
        ("Why does 7 / 2 print 3?", "Both are ints, so C does integer division and drops the fraction. Write 7.0 / 2 or use float or double variables to get 3.5."),
        ("My for loop runs one time too many or too few. Why?", "Check the condition: i &lt; 5 runs for 0&ndash;4 (5 times); i &lt;= 5 runs for 0&ndash;5 (6 times). Array loops should use i &lt; n."),
        ("What is a garbage value?", "Whatever happened to be in that memory before. A local variable that is not given a value contains garbage, so always initialise, for example sum = 0."),
        ("Do I need conio.h and getch()?", "No. They come from old Turbo C and are not standard. Modern IDEs keep the window open, or you can run the program from a terminal."),
        ("What is the difference between = and ==?", "= assigns (stores a value). == compares and gives true or false. Writing if (a = 5) is a common bug: it stores 5 and is always true."),
        ("Which IDE should I use?", "Code::Blocks is free and simple for beginners. VS Code with a C compiler is popular too. On a phone, apps like Cxxdroid work."),
    ],
)
