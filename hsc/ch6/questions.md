# Database Management System: Practice questions

## Questions and answers

### Multiple choice

Click an answer for instant feedback.

**1. Which uniquely identifies each record in a table?**  
a. Foreign key  b. Primary key  c. Composite field  d. Secondary key  
Answer: b. Primary key. Unique and never empty.

**2. Information combined together in several fields is called a…**  
a. record  b. data  c. file  d. report  
Answer: a. record. A row of a table.

**3. A private key is used in…**  
a. symmetric algorithms  b. asymmetric algorithms  c. symmetric logarithms  d. asymmetric logarithms  
Answer: b. asymmetric algorithms. Public and private key pairs.

**4. SQL stands for…**  
a. Structured Query Language  b. Simple Query Language  c. System Query Logic  d. Sequential Question Language  
Answer: a. Structured Query Language. The language of relational databases.

**5. To find who got GPA 5.00 the query needs…**  
a. WHERE "GPA" = "5.00"  b. WHERE "GPA", "5.00"  c. WHERE GPA = 5.00  d. WHERE GPA is 5.00  
Answer: c. WHERE GPA = 5.00. Column name, operator, value.

**6. What is the relation between a primary key and a foreign key? (i) one to one (ii) one to many (iii) many to many**  
a. i and ii  b. i and iii  c. ii and iii  d. i, ii and iii  
Answer: a. i and ii. A foreign key refers to a primary key, typically one-to-one or one-to-many; many-to-many needs a junction table.

**7. Main responsibilities of a DBMS: (i) creating databases (ii) data entry and storage (iii) reporting and printing data**  
a. i and ii  b. i and iii  c. ii and iii  d. i, ii and iii  
Answer: d. i, ii and iii. All three.

**8. A column is also called a…**  
a. record  b. field  c. tuple  d. file  
Answer: b. field. A row is a record.

**9. Which is a DDL command?**  
a. SELECT  b. INSERT  c. CREATE  d. UPDATE  
Answer: c. CREATE. DDL defines tables: CREATE, DROP.

**10. Which command removes a whole table?**  
a. DELETE TABLE  b. DROP TABLE  c. REMOVE TABLE  d. CLEAR TABLE  
Answer: b. DROP TABLE. DELETE removes rows, DROP removes the table.

**11. Which operator means 'not equal' in SQL?**  
a. !==  b. <>  c. =/  d. ><  
Answer: b. <>. SQLite also accepts !=.

**12. SELECT * FROM student WHERE section = morning; gives an error because…**  
a. SELECT is wrong  b. text must be in quotes  c. * is not allowed  d. WHERE is not allowed  
Answer: b. text must be in quotes. Without quotes, morning is treated as a column name.

**13. A student can join many clubs and a club has many students. This relation is…**  
a. one-to-one  b. one-to-many  c. many-to-many  d. no relation  
Answer: c. many-to-many. It needs a third (junction) table.

**14. Which is free and open source?**  
a. Oracle  b. Microsoft SQL Server  c. SQLite  d. Microsoft Access  
Answer: c. SQLite. MySQL and PostgreSQL are too.

**15. SQL is called a declarative language because…**  
a. it declares variables  b. you say what you want, not how  c. it has no keywords  d. it runs line by line  
Answer: b. you say what you want, not how. The database decides how to find it.

### Short questions

**1. What is a database?**

An organised collection of related data, stored so that it can be easily searched, updated and managed.

**2. What is an RDBMS?**

A relational database management system: software that stores data in related tables and manages it with SQL, such as MySQL or SQLite.

**3. What is data encryption?**

Converting readable data (plain text) into an unreadable form (cipher text) so that only someone with the right key can read it.

**4. What is a cipher text?**

The scrambled, unreadable form of a message after encryption.

**5. What is the difference between a primary key and a foreign key?**

A primary key uniquely identifies each row of its own table; a foreign key is a column that refers to the primary key of another table, creating a relation.

**6. Why is SQL called a declarative language?**

Because you state what result you want, and the database works out the steps to produce it.

### Creative questions

Board format: (a) knowledge, (b) understanding, (c) application, (d) higher-order thinking. Try first, then open the solution.

> **Question 1.** A school keeps a teacher table (TID, T_NAME, Subject) and a routine table (TID, Group, Time). (a) What is a database? (b) Why is SQL called a declarative programming language? (c) Describe the data types of the teacher table. (d) How can you create a relation between the two tables? Explain.

**Solution to question 1**

1. (a) An organised collection of related data that can be easily accessed and managed.
2. (b) In SQL you describe the result you want (for example SELECT ... WHERE ...), not the step-by-step method; the DBMS decides how to get it.
3. (c) TID: integer (a number identifying the teacher); T_NAME: text; Subject: text.
4. (d) Make TID the primary key of the teacher table and use TID in the routine table as a foreign key. One teacher can have many routine entries, so it is a one-to-many relation; a join on teacher.TID = routine.TID shows each class with its teacher's name and subject.

> **Question 2.** Three students were asked to find a student's data in the school's result database. The first used a conditional command, the second sorted the table by hand and searched, and the third used the search feature and was fastest. (a) What is data encryption? (b) Describe the type of database used to store NID information. (c) Explain the strategy of the second student. (d) What strategy did the third student use? Why was it the fastest?

**Solution to question 2**

1. (a) Converting data into a coded form so that only authorised people with the key can read it.
2. (b) A large, secure relational (government) database in which each citizen's NID number is the primary key, linked to other services such as passport and tax.
3. (c) Sorting arranges records in order (for example by roll), so the student can scan in order or jump to the right part, which is slower and done by hand.
4. (d) The third student used the database's search, an indexed query such as SELECT * FROM result WHERE roll = 15. The DBMS uses indexes and keys to go straight to the matching record without reading every row, so it is the fastest and least error-prone.

> **Question 3.** The authority decided to update the voter list of an area. Surveyors collected voters' name, father's name, religion, date of birth and location; a database was created. Another file was created using date of birth, name and age for statistics. (a) What is SQL? (b) Explain the differences between a primary key and a foreign key. (c) Describe the data types that will be used for the voter list. (d) How will you make a relation between the two files? Explain.

**Solution to question 3**

1. (a) Structured Query Language, used to create and work with relational databases.
2. (b) A primary key uniquely identifies each row of its own table and cannot be null; a foreign key in another table refers to that primary key to link the tables, and its values may repeat.
3. (c) voter_id: integer (primary key); name, father's name, religion, location: text; date of birth: date.
4. (d) Add voter_id to the statistics file as a foreign key. Each statistics row then refers to exactly one voter (one-to-one), and a join on voter_id combines them. Better still, age can be calculated from date of birth by a query, avoiding duplicate data that could become inconsistent.
