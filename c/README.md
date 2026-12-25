# C language, made easy · সি ভাষা, সহজ করে

100 lessons and more than 300 explained terms, in English and Bangla, for people who have never programmed.
Read them here: https://abrarhayatnadim.github.io/teaching/c/

The lessons follow the section numbers of *The C Programming Language*, 2nd edition, by Brian W. Kernighan and
Dennis M. Ritchie, so they can be used beside the book. The book itself, its text, programs and exercises are not
included. All explanations, stories and programs here are original.

```
lessons/1.txt … 9.txt   the lessons: explanation, examples, story, question and terms (9.txt = appendices)
code/                   the C programs, one for each lesson
web/                    pictures, the two players and the styles
record.py               runs a program in gdb and records every line, variable and output
build.py                checks the stories, records the programs and writes the web pages
```

## Build

Needs Python 3, gcc and gdb on Linux.

```
python3 c/build.py ../abrarhayatnadim.github.io/teaching/c
```

The build stops if a program does not compile with `-Wall -Wextra -Werror`, or if a story has two things in one place
or a question without a right and a wrong answer.

## Try a program

```
gcc c/code/ch1_hello.c -o hello -lm && ./hello
```

## A lesson

```
## 5.1 Pointers and addresses · পয়েন্টার ও ঠিকানা
EN: explanation            BN: ব্যাখ্যা
TECH: real software || বাস্তব সফটওয়্যার
WARN: common mistake || সাধারণ ভুল
@ id picture place =value Label|লেবেল; ~id … (~ = hidden at first; places 1a–5a above, 1b–5b below)
> What happens. || কী হয়। || x>3b, +y, -y, v=7, *v, m:"Hi|হাই", p->x, p-/x
? Question || প্রশ্ন
! id Right because … || ঠিক …
x id Wrong because … || ভুল …
CODE ch5_address.c args=a,b <typed input
TERM word | শব্দ | meaning | মানে
```
