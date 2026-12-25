# Database Management System: Worked examples

## Solved examples

Think about the answer first, then click to see it worked out.

**1. Why is a DBMS better than storing student records in separate files?**

1. With files, each new need (search by name, add e-mail) needs a new program and data gets repeated.
2. A DBMS stores data once in related tables, searches and updates it with simple queries, avoids duplication, controls who can see what, and supports backups.

**2. In a student table with name, roll, class, section and phone, which column can be the primary key? If none, what can you do?**

1. None alone: names repeat, roll numbers repeat in different classes, some phones are missing (null) or shared.
2. Use a composite key (class + section + roll), or better, add an auto-increment id column.

**3. Identify the relation: (i) student_info and student_contact, one row each per student; (ii) student and result; (iii) student and club.**

1. (i) One-to-one.
2. (ii) One-to-many: one student has many result rows.
3. (iii) Many-to-many: needs a third table such as student_club(roll, club_name).

**4. Write SQL to create a table *teacher* with tid, name and subject, and insert one teacher.**

1. CREATE TABLE teacher (tid INTEGER, name TEXT, subject TEXT); INSERT INTO teacher (tid, name, subject) VALUES (101, 'Mr. Rayhan', 'English');

**5. Find the names of students who got GPA 5.00 from a table Student(Roll, Name, GPA).**

1. `SELECT Name FROM Student WHERE GPA = 5.00;`
2. WHERE filters the rows; only the Name column is shown.

**6. Show class 9 students who are in the morning section, and then students who are in class 8, 9 or 10.**

1. `SELECT * FROM student WHERE class = 9 AND section = 'morning';`
2. `SELECT * FROM student WHERE class IN (8, 9, 10);` (same as class = 8 OR class = 9 OR class = 10).

**7. Fardeen Munir was entered with the wrong class and roll. Correct it to class 10, roll 3.**

1. `UPDATE student SET class = 10, roll = 3 WHERE name = 'Fardeen Munir';`
2. If two students share that name, add more conditions (class, roll, section) so only the wrong record changes.

**8. Show each student's name with their subjects and marks, using student_info(roll, name) and result(roll, subject, marks).**

1. SELECT name, result.roll, subject, marks FROM result, student_info WHERE result.roll = student_info.roll;
2. Try it in the playground.

**9. Encrypt HELLO with a Caesar shift of 3. Is this symmetric or asymmetric?**

1. H→K, E→H, L→O, L→O, O→R: **KHOOR**.
2. Symmetric: the same key (3) encrypts and decrypts.
