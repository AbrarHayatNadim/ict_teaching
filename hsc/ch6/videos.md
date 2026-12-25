# Database Management System: lesson video scripts

Each topic on the web page starts with a short interactive video. These are the words of every scene, so the lesson can also be told in class without a screen. Questions marked **Your turn** stop the video until the student answers.

## 1. Database and DBMS: the register and the clerk

1. A school once kept everything in paper registers. Finding which days one child was absent meant turning hundreds of pages.
2. A **database** is that register kept by a computer, neatly organised. The **DBMS** is the clerk: ask it, and it finds, adds, changes or deletes records in seconds.
3. Most databases today are **relational**: data in linked tables. Newer **NoSQL** databases store data in other shapes for some web apps.
   - **Your turn:** The software between the user and the database is the… (DBMS / RAM / browser). Answer: **DBMS**. Database management system.

## 2. Tables: columns and rows

1. A table is like the class register: the first row holds the headings, and every other row is one student.
2. Each column is a **field**, one kind of information, with a data type such as text or integer. Here the 'class' field is an integer.
3. Each row is a **record**: everything about one student.
   - **Your turn:** All the information about one student in a table is a… (field / record / data type). Answer: **record**. A row is a record.

## 3. Keys: one label for one person

1. Can we find one student by name? No: there may be two Mizanur Rahmans. Roll numbers repeat in every class. We need something unique.
2. A **primary key** is like a national ID number: unique for every record and never empty. Often an **id** with auto increment does the job: 1, 2, 3…
3. Sometimes several columns together are unique: class + section + roll. That is a **composite key**. And a missing value is **NULL**, which is not the same as 0.
   - **Your turn:** Which makes the best primary key? (name / an auto-increment id / phone number). Answer: **an auto-increment id**. It is always unique and never empty.

## 4. Relations: how tables hold hands

1. **One-to-one**: each student has exactly one contact card. Both tables are linked by roll.
2. **One-to-many**: one student has many rows in the result table, one per subject.
3. **Many-to-many**: many students join many clubs. A third table, student_club, stores the pairs. The column that points to another table's primary key is a **foreign key**.
   - **Your turn:** One student with many exam results is which relation? (one-to-one / one-to-many / many-to-many). Answer: **one-to-many**. One row matches many rows.

## 5. SQL: asking the database

1. In C or Python you tell the computer **how**, step by step. In SQL you just say **what** you want: 'show me all class 9 students'. That is a **declarative** language.
2. Two families of commands. **DDL** builds the shelves: CREATE and DROP tables. **DML** handles what is on them: INSERT, SELECT, UPDATE, DELETE.
   - **Your turn:** Which command family creates tables? (DDL / DML). Answer: **DDL**. Data Definition Language.

## 6. Creating a table

1. Open (or create) a database file: **sqlite3 school.db**. It is like getting a new, empty register.
2. **CREATE TABLE student (…)** rules the columns and writes the headings, each with its data type.
3. Text values always go in single quotes: 'morning'. Without quotes, SQL thinks morning is a column and complains.
   - **Your turn:** How must a text value be written in SQL? (without quotes / in single quotes / in brackets). Answer: **in single quotes**. Otherwise it is read as a column name.

## 7. INSERT and SELECT ... WHERE

1. **INSERT INTO student … VALUES (…)** writes a new line in the register.
2. **SELECT * FROM student** reads every row. Add **WHERE class = 9**, and only the class 9 rows remain, like a sieve.
3. Combine filters with **AND** (both must match) or **OR** (either). class = 9 AND section = 'morning' keeps just two.
   - **Your turn:** Which keyword filters the rows of a SELECT? (FROM / WHERE / INTO). Answer: **WHERE**. WHERE keeps only rows that match.

## 8. UPDATE, DELETE and joins

1. **UPDATE … SET class = 10 WHERE name = 'Fardeen Munir'** corrects an entry. Without a precise WHERE, it would change every row!
2. **DELETE FROM … WHERE …** rubs out matching rows. Add extra conditions so you delete only the one you mean.
3. A **join** puts two tables side by side and matches rows with the same roll: WHERE result.roll = student_info.roll. Now each mark has a name beside it.
   - **Your turn:** What happens if you run DELETE FROM student; with no WHERE? (Nothing / All rows are deleted / Only the first row). Answer: **All rows are deleted**. Always add a WHERE condition.

## 9. Data security and encryption

1. First protect against loss: take regular **backups** and keep them in another place, because fire or flood can destroy one building.
2. **Encryption** turns plain text into secret **cipher text**. Caesar moved each letter 3 places: HELLO becomes KHOOR. Only someone with the key can turn it back.
3. **Symmetric**: one shared secret key locks and unlocks. **Asymmetric**: a public key locks, and only the owner's private key unlocks, like a post box anyone can drop letters into.
   - **Your turn:** In asymmetric encryption, which key decrypts the message? (the public key / the receiver's private key). Answer: **the receiver's private key**. Only the private key can unlock it.

## 10. RDBMS in real life

1. **Edgar F. Codd** invented the relational model and set 12 rules. In short: everything is in tables, and any value can be found by table, key and column.
2. Big companies run **ERP** software: accounts, stock, salaries and customers share one database across all branches.
3. Governments store NID, passports and land records. When databases are linked, your SSC and HSC results reach the university, and you don't fill the same form again.
   - **Your turn:** Software that links a company's accounts, stock and payroll in one database is called… (ERP / HTML / OTP). Answer: **ERP**. Enterprise Resource Planning.
