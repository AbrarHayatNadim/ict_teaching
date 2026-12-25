# Programming Language: Student FAQ

## Questions students often ask

**Why does my program say "undefined reference to sqrt"?**  
On Linux, programs that use math.h must be linked with the maths library: gcc file.c -lm.

**Why does scanf need & but not for strings?**  
scanf needs the address of the variable. &x gives the address of x. An array's name already is the address of its first element, so name needs no &.

**Why does 7 / 2 print 3?**  
Both are ints, so C does integer division and drops the fraction. Write 7.0 / 2 or use float or double variables to get 3.5.

**My for loop runs one time too many or too few. Why?**  
Check the condition: i < 5 runs for 0–4 (5 times); i <= 5 runs for 0–5 (6 times). Array loops should use i < n.

**What is a garbage value?**  
Whatever happened to be in that memory before. A local variable that is not given a value contains garbage, so always initialise, for example sum = 0.

**Do I need conio.h and getch()?**  
No. They come from old Turbo C and are not standard. Modern IDEs keep the window open, or you can run the program from a terminal.

**What is the difference between = and ==?**  
= assigns (stores a value). == compares and gives true or false. Writing if (a = 5) is a common bug: it stores 5 and is always true.

**Which IDE should I use?**  
Code::Blocks is free and simple for beginners. VS Code with a C compiler is popular too. On a phone, apps like Cxxdroid work.
