-- School database used on the HSC Chapter 6 page (run: sqlite3 school.db < school.sql)
CREATE TABLE student (name TEXT, class INTEGER, roll INTEGER, section TEXT);
INSERT INTO student (name, class, roll, section) VALUES ('Mizanur Rahman', 9, 3, 'morning');
INSERT INTO student (name, class, roll, section) VALUES ('Mosharraf Hossain', 9, 4, 'morning');
INSERT INTO student (name, class, roll, section) VALUES ('David Pandey', 9, 2, 'morning');
INSERT INTO student (name, class, roll, section) VALUES ('Promila Ghosh', 8, 2, 'day');
INSERT INTO student (name, class, roll, section) VALUES ('Bazlur Rahman', 8, 1, 'day');
INSERT INTO student (name, class, roll, section) VALUES ('Sourav Das', 9, 1, 'day');
INSERT INTO student (name, class, roll, section) VALUES ('Tamanna Nishat', 10, 1, 'morning');
INSERT INTO student (name, class, roll, section) VALUES ('Maysha', 10, 1, 'day');
CREATE TABLE student_info (roll INTEGER, name TEXT);
CREATE TABLE result (roll INTEGER, subject TEXT, marks REAL);
INSERT INTO student_info (roll, name) VALUES (1, 'Mizanur Rahman'), (2, 'Maysha'), (10, 'Mosharraf Hossain');
INSERT INTO result (roll, subject, marks) VALUES (1, 'Bangla', 79), (1, 'English', 76), (1, 'Mathematics', 74), (2, 'Bangla', 75), (2, 'English', 80), (2, 'Mathematics', 100), (10, 'Bangla', 82), (10, 'English', 70), (10, 'Mathematics', 98);
