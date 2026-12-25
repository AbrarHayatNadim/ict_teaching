# Problem Solving through Programming: Student FAQ

## Questions students often ask

**Why does Python care about spaces at the start of a line?**  
Indentation shows which lines belong inside an if or a loop. Use 4 spaces (Thonny does it for you after a colon). Mixing tabs and spaces causes errors.

**I typed 5 + 3 at input() and got 53. Why?**  
input() gives text. Text + text joins the pieces. Convert first: int(input(...)).

**What is the difference between = and ==?**  
= stores a value in a variable (age = 15). == asks whether two values are equal (age == 15) and gives True or False.

**Why does range(1, 10) stop at 9?**  
The stop number is never included. To include 10, write range(1, 11).

**My program never stops. What happened?**  
Probably an infinite while loop: the condition never becomes false because the counter is not changing. Press Stop (or Ctrl + C) and add the line that updates the counter.

**What does SyntaxError mean?**  
Python could not understand a line: a missing colon, bracket or quote, or a misspelt keyword. The message shows the line number; check just before that point.

**Do I need to install anything to practise?**  
Use the Run box on this page, or install Python and Thonny on a computer. On a phone, apps such as Pydroid 3 work too.

**Is Python used in real jobs?**  
Yes: websites, data analysis, artificial intelligence, automation and science all use Python widely.
