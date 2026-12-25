# Database Management System: Notes

## Lessons: video, simple words and notes

Press play on a video, or step through it with the arrows. Each video stops with a question for you. Tick “Read aloud” to hear it.

### 1. Database and DBMS

> **In simple words:** A database is a well-organised register that a computer keeps. The DBMS is the clerk who finds, adds, changes and protects entries in that register whenever you ask.

*Video: dbms (see videos.md, or play it on the web page)*

- A school stores admissions, attendance, results and fees. Doing this on paper is slow; finding last month's absences takes hours.
- RAM is **volatile** (wiped when power goes off), so data is kept in **files** on disk. But with plain files, every new need (search by name, add e-mail) means writing a new program.
- A **database** is an organised collection of data. A **DBMS** (database management system) is software between the user and the database: it creates databases, adds, removes, updates and searches records, prevents duplicates and produces reports.
- Two broad kinds: **relational** databases (tables; developed about 50 years ago, the most widely used) and **NoSQL** databases (newer, used in some web applications).

### 2. Tables, fields, records and data types

> **In simple words:** A table is like the class register: each column is one kind of information (name, roll, class), and each row is one student.

*Video: table (see videos.md, or play it on the web page)*

- A **relational database** keeps data in one or more **tables**, which can be related, for example a student table and a result table.
- The **table header** lists column names and their data types; the **body** holds the data. A column is a **field**; a row is a **record**.
- Each column has a **data type**: text, integer, decimal (real), date, and so on.
- Popular RDBMS: Oracle, MySQL, Microsoft SQL Server, PostgreSQL, Microsoft Access, SQLite. MySQL, PostgreSQL and SQLite are free and open source.

### 3. Null values and keys

> **In simple words:** A primary key is like a national ID number: no two people share it, so it points to exactly one person. Names cannot do that, because many people share a name.

*Video: key (see videos.md, or play it on the web page)*

- **Null**: no value (unknown or not given), for example a student without a phone number. Null is not 0 and not an empty string.
- **Primary key**: a column whose value is unique for every record and never empty. Names, roll numbers and phone numbers usually fail (repeats across classes). The NID number works for adult citizens.
- **Composite key**: several columns together form the key, for example class + section + roll.
- In practice a numeric **id** column with **auto increment** is added: the database gives each new record the next number automatically.

### 4. Relations between tables

> **In simple words:** Relations are like family links in a register: one student has one contact card (one-to-one), one student has many exam results (one-to-many), and many students join many clubs (many-to-many).

*Video: rel (see videos.md, or play it on the web page)*

- **One-to-one**: one row of a table relates to exactly one row of another (student_info and student_contact, linked by roll).
- **One-to-many**: one row relates to many rows of another (one student, many rows in result).
- **Many-to-many**: a student can join many clubs and a club has many students. It needs a third table (student_club) that holds pairs of keys.
- A **foreign key** is a column in one table that refers to the primary key of another table; it creates the relation.

### 5. SQL: talking to a database

> **In simple words:** SQL is the language for asking a database questions. You say what you want, 'show me all class 9 students', and the database works out how to find them.

*Video: sql (see videos.md, or play it on the web page)*

- **SQL** (Structured Query Language) is used in relational databases to create, read, update and delete data. Each database has small differences, but all follow standard SQL.
- SQL is **declarative**: you say *what* you want. C and Python are **procedural**: you say step by step *how*. That makes SQL easier for non-programmers.
- **DDL** (Data Definition Language) creates, deletes and changes tables: CREATE, DROP. **DML** (Data Manipulation Language) works with the data: INSERT, SELECT, UPDATE, DELETE.
- Keywords may be in capitals or small letters; capitals are the usual style.

### 6. SQLite: creating a database and tables

> **In simple words:** Creating a table is like ruling the columns of a new register and writing the headings at the top before any student's name is entered.

*Video: create (see videos.md, or play it on the web page)*

**SQLite** is free and small, used inside web, desktop and mobile apps. Download it from sqlite.org; tools such as DB Browser for SQLite and SQLiteStudio give it a graphical interface.

```c
$ sqlite3 school.db          -- create or open the database
sqlite> CREATE TABLE student (name TEXT, class INTEGER, roll INTEGER, section TEXT);
sqlite> DROP TABLE student;     -- delete the table
sqlite> .quit
```

Text values go in single quotes: `'morning'`. Without quotes, SQL thinks morning is a column name and gives an error.

### 7. INSERT and SELECT

> **In simple words:** INSERT writes a new line in the register. SELECT reads from it, and WHERE is the filter: 'only class 9', 'only the morning shift'.

*Video: query (see videos.md, or play it on the web page)*

```c
INSERT INTO student (name, class, roll, section) VALUES ('Mizanur Rahman', 9, 3, 'morning');
SELECT * FROM student;                         -- every column, every row
SELECT name, class FROM student;               -- only two columns
SELECT * FROM student WHERE class = 9;
SELECT * FROM student WHERE class = 9 AND section = 'morning';
SELECT * FROM student WHERE class = 9 OR section = 'morning';
SELECT * FROM student WHERE class <> 9 AND section = 'morning';
SELECT * FROM student WHERE class IN (8, 9, 10);
```

Operators: **=** equal, **<>** not equal, **> >= < <=**. In SQLite, `.mode column` and `.headers on` show results in neat columns.

### 8. UPDATE, DELETE and joining tables

> **In simple words:** UPDATE corrects an entry, DELETE rubs one out, and a join puts two registers side by side and matches the rows that have the same roll number.

*Video: update (see videos.md, or play it on the web page)*

```c
UPDATE student SET class = 10, roll = 3 WHERE name = 'Fardeen Munir';
DELETE FROM student WHERE name = 'Fardeen Munir' AND class = 10 AND roll = 1 AND section = 'day';
```

Be careful: a DELETE or UPDATE without a precise WHERE changes **every** matching row (without WHERE, all rows). Add extra conditions for safety.

**Joining** combines related tables. student_info(roll, name) and result(roll, subject, marks) share roll:

```c
SELECT name, result.roll, subject, marks
FROM result, student_info
WHERE result.roll = student_info.roll;
```

Because both tables have a roll column, write `result.roll` to say which one; plain `roll` is ambiguous.

### 9. Data security and encryption

> **In simple words:** Encryption is writing a letter in a secret code that only your friend knows how to read. Even if someone steals the letter, they see only nonsense.

*Video: security (see videos.md, or play it on the web page)*

- Protect against **data loss**: take regular **backups** and keep them in a different place (fire, flood and disk crashes can destroy one site).
- Protect **privacy**: passwords and permissions decide who can read or change each table.
- **Encryption** turns readable **plain text** into unreadable **cipher text**; the receiver **decrypts** it. Julius Caesar shifted letters to hide messages; the science is called **cryptography**.
- **Symmetric key**: the same secret key encrypts and decrypts. Fast, but the key must be shared secretly, and a site with a million customers would need a million keys.
- **Asymmetric key**: each user has a **public key** (shared with everyone) and a **private key** (kept secret). Data encrypted with B's public key can only be decrypted with B's private key.

### 10. RDBMS characteristics and uses

> **In simple words:** A good database works like a well-run office: everything is filed in tables, any file can be found by its label, and the clerks can change how they store things without the customers noticing.

*Video: rdbms (see videos.md, or play it on the web page)*

- **Edgar F. Codd** proposed the relational model and 12 rules for relational databases. Common characteristics: all data is kept in tables; any value can be found using table name, primary key and column name; data can be inserted, updated and deleted with queries; changes in physical storage do not affect users; data can be spread over many drives but looks like one database to the user.
- **Uses**: national ID, passports, driving licences, tax, land and agriculture records; e-commerce, banking, schools and results.
- **Corporate databases**: large companies use **ERP** (Enterprise Resource Planning) software whose modules (accounts, inventory, payroll, customers) share one database across branches.
- **Government databases**: linked databases avoid citizens filling the same forms again and again; for example, education boards share SSC and HSC results with universities for admission. Data-driven decisions need well-synchronised, secure databases.
