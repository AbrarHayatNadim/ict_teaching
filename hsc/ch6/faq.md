# Database Management System: Student FAQ

## Questions students often ask

**Is Excel a database?**  
A spreadsheet can hold tables, but it is not a DBMS: it lacks relations, keys, SQL queries, multi-user control and strong security. For small lists Excel is fine; for a school's records use a database.

**What is the difference between DELETE and DROP?**  
DELETE FROM student WHERE ... removes some rows but keeps the table. DROP TABLE student removes the whole table and its structure.

**Why do I get 'no such column' when my query looks right?**  
Usually a text value without quotes, such as section = morning. Write section = 'morning'. Also check the spelling of the column name.

**What is the difference between null and 0?**  
0 is a number. Null means 'no value / unknown'. A student with no phone has a null phone, not phone 0.

**Why does a join need table.column?**  
When both tables have a column with the same name (such as roll), SQL must know which one you mean: result.roll or student_info.roll.

**Are SQL keywords case-sensitive?**  
No: SELECT and select both work. Capitals are the usual style so keywords stand out. The text values inside quotes, though, are compared exactly.

**Which database should I learn first?**  
SQLite: no server to install, one file per database, and the same SQL works in MySQL and PostgreSQL later.
