# Java, made easy · জাভা, সহজ করে

187 lessons and more than 500 explained terms, in English and Bangla, for people who have never programmed.
Read them here: https://abrarhayatnadim.github.io/teaching/java/

The chapters follow the order of *Java: The Complete Reference*, 11th edition, by Herbert Schildt, so they can be used
beside the book. The book itself, its text and its programs are not included. All explanations, stories and programs
here are original. The programs compile for Java 11 (one lesson, "After the book", needs Java 21).

```
lessons/1.txt … 35.txt, 99.txt   the lessons (99.txt = appendices)
code/Name.java                   one program for each lesson
code/name/                       lessons with several files; run.txt lists the commands
Recorder.java                    runs a program line by line and records lines, variables, objects and output
record.py                        records programs, runs command sessions, opens windows and takes pictures
Tom.java                         starts a small Tomcat server for chapter 35
build.py                         writes the web pages, with the page writer and players of ../c
```

## Build

Needs Linux with Python 3 and JDK 21. For the window chapters also `xvfb openbox xdotool imagemagick
x11-xserver-utils`, for the servlets `libtomcat9-java`.

```
python3 java/build.py ../abrarhayatnadim.github.io/teaching/java
```

The build stops if a program does not compile with all warnings on, or if a story or question has a mistake.
The first build takes some minutes; results are kept in /tmp/java_recordings.

## Try a program

```
java java/code/Hello.java
```

The format of a lesson is described in [../c/README.md](../c/README.md). In addition:

```
CODE Hello.java args=a,b jvm=-ea rel=21 <typed input     recorded line by line
CODE* Name.java                                          only the program and its result (threads, network)
RUN folder                                               the commands in run.txt, @ = done quietly
GUI Name.java click 60,40;type Rina;key Return;shot      a real window; one SHOT line for each picture
SHOT caption || ছবির কথা
```
