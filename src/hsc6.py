import html as _h


def C(code):
    return '<pre class="code">' + _h.escape(code.strip("\n")) + "</pre>"


CH = dict(
    slug="hsc-6", level="HSC", num=6, repo="hsc/ch6", pages="190&ndash;212",
    title="Database Management System",
    tagline="What databases and DBMS are, tables, keys and relations, SQL in SQLite (create, insert, select, update, delete, join), data security and encryption, and how organisations use RDBMS.",
    extra_js=["sqlmini.js", "schooldb.js", "demos.js"],
    repo_files=[("code/", "school.sql (the sample database) and queries.sql; run with: sqlite3 school.db &lt; school.sql")],
    topics=[
        dict(id="t-dbms", video="dbms", title="Database and DBMS",
             simple="A database is a well-organised register that a computer keeps. The DBMS is the clerk who finds, adds, changes and protects entries in that register whenever you ask.",
             notes="""<ul><li>A school stores admissions, attendance, results and fees. Doing this on paper is slow; finding last month's absences takes hours.</li>
        <li>RAM is <b>volatile</b> (wiped when power goes off), so data is kept in <b>files</b> on disk. But with plain files, every new need (search by name, add e-mail) means writing a new program.</li>
        <li>A <b>database</b> is an organised collection of data. A <b>DBMS</b> (database management system) is software between the user and the database: it creates databases, adds, removes, updates and searches records, prevents duplicates and produces reports.</li>
        <li>Two broad kinds: <b>relational</b> databases (tables; developed about 50 years ago, the most widely used) and <b>NoSQL</b> databases (newer, used in some web applications).</li></ul>"""),
        dict(id="t-table", video="table", title="Tables, fields, records and data types",
             simple="A table is like the class register: each column is one kind of information (name, roll, class), and each row is one student.",
             notes="""<ul><li>A <b>relational database</b> keeps data in one or more <b>tables</b>, which can be related, for example a student table and a result table.</li>
        <li>The <b>table header</b> lists column names and their data types; the <b>body</b> holds the data. A column is a <b>field</b>; a row is a <b>record</b>.</li>
        <li>Each column has a <b>data type</b>: text, integer, decimal (real), date, and so on.</li>
        <li>Popular RDBMS: Oracle, MySQL, Microsoft SQL Server, PostgreSQL, Microsoft Access, SQLite. MySQL, PostgreSQL and SQLite are free and open source.</li></ul>"""),
        dict(id="t-key", video="key", title="Null values and keys",
             simple="A primary key is like a national ID number: no two people share it, so it points to exactly one person. Names cannot do that, because many people share a name.",
             notes="""<ul><li><b>Null</b>: no value (unknown or not given), for example a student without a phone number. Null is not 0 and not an empty string.</li>
        <li><b>Primary key</b>: a column whose value is unique for every record and never empty. Names, roll numbers and phone numbers usually fail (repeats across classes). The NID number works for adult citizens.</li>
        <li><b>Composite key</b>: several columns together form the key, for example class + section + roll.</li>
        <li>In practice a numeric <b>id</b> column with <b>auto increment</b> is added: the database gives each new record the next number automatically.</li></ul>"""),
        dict(id="t-rel", video="rel", title="Relations between tables",
             simple="Relations are like family links in a register: one student has one contact card (one-to-one), one student has many exam results (one-to-many), and many students join many clubs (many-to-many).",
             notes="""<ul><li><b>One-to-one</b>: one row of a table relates to exactly one row of another (student_info and student_contact, linked by roll).</li>
        <li><b>One-to-many</b>: one row relates to many rows of another (one student, many rows in result).</li>
        <li><b>Many-to-many</b>: a student can join many clubs and a club has many students. It needs a third table (student_club) that holds pairs of keys.</li>
        <li>A <b>foreign key</b> is a column in one table that refers to the primary key of another table; it creates the relation.</li></ul>"""),
        dict(id="t-sql", video="sql", title="SQL: talking to a database",
             simple="SQL is the language for asking a database questions. You say what you want, 'show me all class 9 students', and the database works out how to find them.",
             notes="""<ul><li><b>SQL</b> (Structured Query Language) is used in relational databases to create, read, update and delete data. Each database has small differences, but all follow standard SQL.</li>
        <li>SQL is <b>declarative</b>: you say <i>what</i> you want. C and Python are <b>procedural</b>: you say step by step <i>how</i>. That makes SQL easier for non-programmers.</li>
        <li><b>DDL</b> (Data Definition Language) creates, deletes and changes tables: CREATE, DROP. <b>DML</b> (Data Manipulation Language) works with the data: INSERT, SELECT, UPDATE, DELETE.</li>
        <li>Keywords may be in capitals or small letters; capitals are the usual style.</li></ul>"""),
        dict(id="t-create", video="create", title="SQLite: creating a database and tables",
             simple="Creating a table is like ruling the columns of a new register and writing the headings at the top before any student's name is entered.",
             notes="""<p><b>SQLite</b> is free and small, used inside web, desktop and mobile apps. Download it from sqlite.org; tools such as DB Browser for SQLite and SQLiteStudio give it a graphical interface.</p>""" + C("""$ sqlite3 school.db          -- create or open the database
sqlite> CREATE TABLE student (name TEXT, class INTEGER, roll INTEGER, section TEXT);
sqlite> DROP TABLE student;     -- delete the table
sqlite> .quit""") + """<p>Text values go in single quotes: <code>'morning'</code>. Without quotes, SQL thinks morning is a column name and gives an error.</p>"""),
        dict(id="t-query", video="query", title="INSERT and SELECT",
             simple="INSERT writes a new line in the register. SELECT reads from it, and WHERE is the filter: 'only class 9', 'only the morning shift'.",
             notes=C("""INSERT INTO student (name, class, roll, section) VALUES ('Mizanur Rahman', 9, 3, 'morning');
SELECT * FROM student;                         -- every column, every row
SELECT name, class FROM student;               -- only two columns
SELECT * FROM student WHERE class = 9;
SELECT * FROM student WHERE class = 9 AND section = 'morning';
SELECT * FROM student WHERE class = 9 OR section = 'morning';
SELECT * FROM student WHERE class <> 9 AND section = 'morning';
SELECT * FROM student WHERE class IN (8, 9, 10);""") + """<p>Operators: <b>=</b> equal, <b>&lt;&gt;</b> not equal, <b>&gt; &gt;= &lt; &lt;=</b>. In SQLite, <code>.mode column</code> and <code>.headers on</code> show results in neat columns.</p>"""),
        dict(id="t-update", video="update", title="UPDATE, DELETE and joining tables",
             simple="UPDATE corrects an entry, DELETE rubs one out, and a join puts two registers side by side and matches the rows that have the same roll number.",
             notes=C("""UPDATE student SET class = 10, roll = 3 WHERE name = 'Fardeen Munir';
DELETE FROM student WHERE name = 'Fardeen Munir' AND class = 10 AND roll = 1 AND section = 'day';""") + """<p>Be careful: a DELETE or UPDATE without a precise WHERE changes <b>every</b> matching row (without WHERE, all rows). Add extra conditions for safety.</p>
      <p><b>Joining</b> combines related tables. student_info(roll, name) and result(roll, subject, marks) share roll:</p>""" + C("""SELECT name, result.roll, subject, marks
FROM result, student_info
WHERE result.roll = student_info.roll;""") + """<p>Because both tables have a roll column, write <code>result.roll</code> to say which one; plain <code>roll</code> is ambiguous.</p>"""),
        dict(id="t-security", video="security", title="Data security and encryption",
             simple="Encryption is writing a letter in a secret code that only your friend knows how to read. Even if someone steals the letter, they see only nonsense.",
             notes="""<ul><li>Protect against <b>data loss</b>: take regular <b>backups</b> and keep them in a different place (fire, flood and disk crashes can destroy one site).</li>
        <li>Protect <b>privacy</b>: passwords and permissions decide who can read or change each table.</li>
        <li><b>Encryption</b> turns readable <b>plain text</b> into unreadable <b>cipher text</b>; the receiver <b>decrypts</b> it. Julius Caesar shifted letters to hide messages; the science is called <b>cryptography</b>.</li>
        <li><b>Symmetric key</b>: the same secret key encrypts and decrypts. Fast, but the key must be shared secretly, and a site with a million customers would need a million keys.</li>
        <li><b>Asymmetric key</b>: each user has a <b>public key</b> (shared with everyone) and a <b>private key</b> (kept secret). Data encrypted with B's public key can only be decrypted with B's private key.</li></ul>"""),
        dict(id="t-rdbms", video="rdbms", title="RDBMS characteristics and uses",
             simple="A good database works like a well-run office: everything is filed in tables, any file can be found by its label, and the clerks can change how they store things without the customers noticing.",
             notes="""<ul><li><b>Edgar F. Codd</b> proposed the relational model and 12 rules for relational databases. Common characteristics: all data is kept in tables; any value can be found using table name, primary key and column name; data can be inserted, updated and deleted with queries; changes in physical storage do not affect users; data can be spread over many drives but looks like one database to the user.</li>
        <li><b>Uses</b>: national ID, passports, driving licences, tax, land and agriculture records; e-commerce, banking, schools and results.</li>
        <li><b>Corporate databases</b>: large companies use <b>ERP</b> (Enterprise Resource Planning) software whose modules (accounts, inventory, payroll, customers) share one database across branches.</li>
        <li><b>Government databases</b>: linked databases avoid citizens filling the same forms again and again; for example, education boards share SSC and HSC results with universities for admission. Data-driven decisions need well-synchronised, secure databases.</li></ul>"""),
    ],
    demos="""      <div class="demo">
        <h3>SQL playground</h3>
        <p class="note">A sample school database (tables <b>student</b>, <b>student_info</b>, <b>result</b>) is already loaded. Choose a query or write your own and press Run. Changes stay until you press Reset database. This small engine understands the SQL in this chapter and gave the same answers as SQLite on every query below.</p>
        <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px"><select id="sqSel" style="font:600 14px Consolas,monospace;padding:7px;border-radius:8px;max-width:100%"></select></div>
        <textarea id="sqCode" spellcheck="false" style="width:100%;min-height:90px;box-sizing:border-box;font:15px/1.5 Consolas,Menlo,monospace;padding:12px;border-radius:8px;border:1.5px solid #c9d3df;background:#0f1b2a;color:#e8f1f8"></textarea>
        <div class="btns" style="margin:8px 0"><button class="btn" id="sqRun">Run</button><button class="btn ghost" id="sqReset">Reset database</button><button class="btn ghost" id="sqTables">Show tables</button></div>
        <div class="out" id="sqOut" style="overflow-x:auto"></div>
      </div>
      <div class="demo">
        <h3>Encryption: Caesar's secret code</h3>
        <p class="note">Each letter moves forward by the key. The receiver moves it back with the same key (symmetric encryption).</p>
        <input id="ccIn" type="text" value="MEET AT THE LIBRARY" style="width:100%;max-width:460px;font:600 16px Consolas,monospace;padding:8px;border-radius:8px;border:1.5px solid #c9d3df">
        <label style="margin-left:10px">key <input id="ccKey" type="number" value="3" min="0" max="25" style="width:60px"></label>
        <div class="out" id="ccOut"></div>
      </div>""",
    code="""      <p>The same database is on GitHub as <code>school.sql</code>, with all the example queries in <code>queries.sql</code>. To try them in real SQLite:</p>""" + C("""sqlite3 school.db < school.sql
sqlite3 school.db
sqlite> .mode column
sqlite> .headers on
sqlite> SELECT * FROM student WHERE class = 9;""") + """      <p><a class="btn ghost" href="https://github.com/AbrarHayatNadim/ict_teaching/tree/main/hsc/ch6/code">SQL files on GitHub</a></p>""",
    examples=[
        ("Why is a DBMS better than storing student records in separate files?",
         ["With files, each new need (search by name, add e-mail) needs a new program and data gets repeated.", "A DBMS stores data once in related tables, searches and updates it with simple queries, avoids duplication, controls who can see what, and supports backups."]),
        ("In a student table with name, roll, class, section and phone, which column can be the primary key? If none, what can you do?",
         ["None alone: names repeat, roll numbers repeat in different classes, some phones are missing (null) or shared.", "Use a composite key (class + section + roll), or better, add an auto-increment id column."]),
        ("Identify the relation: (i) student_info and student_contact, one row each per student; (ii) student and result; (iii) student and club.",
         ["(i) One-to-one.", "(ii) One-to-many: one student has many result rows.", "(iii) Many-to-many: needs a third table such as student_club(roll, club_name)."]),
        ("Write SQL to create a table <i>teacher</i> with tid, name and subject, and insert one teacher.",
         [C("""CREATE TABLE teacher (tid INTEGER, name TEXT, subject TEXT);
INSERT INTO teacher (tid, name, subject) VALUES (101, 'Mr. Rayhan', 'English');""")]),
        ("Find the names of students who got GPA 5.00 from a table Student(Roll, Name, GPA).",
         ["<code>SELECT Name FROM Student WHERE GPA = 5.00;</code>", "WHERE filters the rows; only the Name column is shown."]),
        ("Show class 9 students who are in the morning section, and then students who are in class 8, 9 or 10.",
         ["<code>SELECT * FROM student WHERE class = 9 AND section = 'morning';</code>", "<code>SELECT * FROM student WHERE class IN (8, 9, 10);</code> (same as class = 8 OR class = 9 OR class = 10)."]),
        ("Fardeen Munir was entered with the wrong class and roll. Correct it to class 10, roll 3.",
         ["<code>UPDATE student SET class = 10, roll = 3 WHERE name = 'Fardeen Munir';</code>", "If two students share that name, add more conditions (class, roll, section) so only the wrong record changes."]),
        ("Show each student's name with their subjects and marks, using student_info(roll, name) and result(roll, subject, marks).",
         [C("""SELECT name, result.roll, subject, marks
FROM result, student_info
WHERE result.roll = student_info.roll;"""), "Try it in the playground."]),
        ("Encrypt HELLO with a Caesar shift of 3. Is this symmetric or asymmetric?",
         ["H&rarr;K, E&rarr;H, L&rarr;O, L&rarr;O, O&rarr;R: <b>KHOOR</b>.", "Symmetric: the same key (3) encrypts and decrypts."]),
    ],
    mcq=[
        ("Which uniquely identifies each record in a table?", ["Foreign key", "Primary key", "Composite field", "Secondary key"], "b", "Unique and never empty."),
        ("Information combined together in several fields is called a&hellip;", ["record", "data", "file", "report"], "a", "A row of a table."),
        ("A private key is used in&hellip;", ["symmetric algorithms", "asymmetric algorithms", "symmetric logarithms", "asymmetric logarithms"], "b", "Public and private key pairs."),
        ("SQL stands for&hellip;", ["Structured Query Language", "Simple Query Language", "System Query Logic", "Sequential Question Language"], "a", "The language of relational databases."),
        ("To find who got GPA 5.00 the query needs&hellip;", ["WHERE \"GPA\" = \"5.00\"", "WHERE \"GPA\", \"5.00\"", "WHERE GPA = 5.00", "WHERE GPA is 5.00"], "c", "Column name, operator, value."),
        ("What is the relation between a primary key and a foreign key? (i) one to one (ii) one to many (iii) many to many", ["i and ii", "i and iii", "ii and iii", "i, ii and iii"], "a", "A foreign key refers to a primary key, typically one-to-one or one-to-many; many-to-many needs a junction table."),
        ("Main responsibilities of a DBMS: (i) creating databases (ii) data entry and storage (iii) reporting and printing data", ["i and ii", "i and iii", "ii and iii", "i, ii and iii"], "d", "All three."),
        ("A column is also called a&hellip;", ["record", "field", "tuple", "file"], "b", "A row is a record."),
        ("Which is a DDL command?", ["SELECT", "INSERT", "CREATE", "UPDATE"], "c", "DDL defines tables: CREATE, DROP."),
        ("Which command removes a whole table?", ["DELETE TABLE", "DROP TABLE", "REMOVE TABLE", "CLEAR TABLE"], "b", "DELETE removes rows, DROP removes the table."),
        ("Which operator means 'not equal' in SQL?", ["!==", "<>", "=/", "><"], "b", "SQLite also accepts !=."),
        ("SELECT * FROM student WHERE section = morning; gives an error because&hellip;", ["SELECT is wrong", "text must be in quotes", "* is not allowed", "WHERE is not allowed"], "b", "Without quotes, morning is treated as a column name."),
        ("A student can join many clubs and a club has many students. This relation is&hellip;", ["one-to-one", "one-to-many", "many-to-many", "no relation"], "c", "It needs a third (junction) table."),
        ("Which is free and open source?", ["Oracle", "Microsoft SQL Server", "SQLite", "Microsoft Access"], "c", "MySQL and PostgreSQL are too."),
        ("SQL is called a declarative language because&hellip;", ["it declares variables", "you say what you want, not how", "it has no keywords", "it runs line by line"], "b", "The database decides how to find it."),
    ],
    short=[
        ("What is a database?", "An organised collection of related data, stored so that it can be easily searched, updated and managed."),
        ("What is an RDBMS?", "A relational database management system: software that stores data in related tables and manages it with SQL, such as MySQL or SQLite."),
        ("What is data encryption?", "Converting readable data (plain text) into an unreadable form (cipher text) so that only someone with the right key can read it."),
        ("What is a cipher text?", "The scrambled, unreadable form of a message after encryption."),
        ("What is the difference between a primary key and a foreign key?", "A primary key uniquely identifies each row of its own table; a foreign key is a column that refers to the primary key of another table, creating a relation."),
        ("Why is SQL called a declarative language?", "Because you state what result you want, and the database works out the steps to produce it."),
    ],
    creative=[
        ("A school keeps a teacher table (TID, T_NAME, Subject) and a routine table (TID, Group, Time).<br>(a) What is a database? (b) Why is SQL called a declarative programming language? (c) Describe the data types of the teacher table. (d) How can you create a relation between the two tables? Explain.",
         ["(a) An organised collection of related data that can be easily accessed and managed.", "(b) In SQL you describe the result you want (for example SELECT ... WHERE ...), not the step-by-step method; the DBMS decides how to get it.",
          "(c) TID: integer (a number identifying the teacher); T_NAME: text; Subject: text.",
          "(d) Make TID the primary key of the teacher table and use TID in the routine table as a foreign key. One teacher can have many routine entries, so it is a one-to-many relation; a join on teacher.TID = routine.TID shows each class with its teacher's name and subject."]),
        ("Three students were asked to find a student's data in the school's result database. The first used a conditional command, the second sorted the table by hand and searched, and the third used the search feature and was fastest.<br>(a) What is data encryption? (b) Describe the type of database used to store NID information. (c) Explain the strategy of the second student. (d) What strategy did the third student use? Why was it the fastest?",
         ["(a) Converting data into a coded form so that only authorised people with the key can read it.", "(b) A large, secure relational (government) database in which each citizen's NID number is the primary key, linked to other services such as passport and tax.",
          "(c) Sorting arranges records in order (for example by roll), so the student can scan in order or jump to the right part, which is slower and done by hand.",
          "(d) The third student used the database's search, an indexed query such as SELECT * FROM result WHERE roll = 15. The DBMS uses indexes and keys to go straight to the matching record without reading every row, so it is the fastest and least error-prone."]),
        ("The authority decided to update the voter list of an area. Surveyors collected voters' name, father's name, religion, date of birth and location; a database was created. Another file was created using date of birth, name and age for statistics.<br>(a) What is SQL? (b) Explain the differences between a primary key and a foreign key. (c) Describe the data types that will be used for the voter list. (d) How will you make a relation between the two files? Explain.",
         ["(a) Structured Query Language, used to create and work with relational databases.", "(b) A primary key uniquely identifies each row of its own table and cannot be null; a foreign key in another table refers to that primary key to link the tables, and its values may repeat.",
          "(c) voter_id: integer (primary key); name, father's name, religion, location: text; date of birth: date.",
          "(d) Add voter_id to the statistics file as a foreign key. Each statistics row then refers to exactly one voter (one-to-one), and a join on voter_id combines them. Better still, age can be calculated from date of birth by a query, avoiding duplicate data that could become inconsistent."]),
    ],
    faq=[
        ("Is Excel a database?", "A spreadsheet can hold tables, but it is not a DBMS: it lacks relations, keys, SQL queries, multi-user control and strong security. For small lists Excel is fine; for a school's records use a database."),
        ("What is the difference between DELETE and DROP?", "DELETE FROM student WHERE ... removes some rows but keeps the table. DROP TABLE student removes the whole table and its structure."),
        ("Why do I get 'no such column' when my query looks right?", "Usually a text value without quotes, such as section = morning. Write section = 'morning'. Also check the spelling of the column name."),
        ("What is the difference between null and 0?", "0 is a number. Null means 'no value / unknown'. A student with no phone has a null phone, not phone 0."),
        ("Why does a join need table.column?", "When both tables have a column with the same name (such as roll), SQL must know which one you mean: result.roll or student_info.roll."),
        ("Are SQL keywords case-sensitive?", "No: SELECT and select both work. Capitals are the usual style so keywords stand out. The text values inside quotes, though, are compared exactly."),
        ("Which database should I learn first?", "SQLite: no server to install, one file per database, and the same SQL works in MySQL and PostgreSQL later."),
    ],
)
