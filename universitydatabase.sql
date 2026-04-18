CREATE TABLE IF NOT EXISTS students (
    studentNo TEXT PRIMARY KEY,             
    gender TEXT CHECK (gender IN ('M','F')) NOT NULL,
    academic_year INTEGER CHECK (academic_year BETWEEN 1 AND 5) NOT NULL, 
    special_needs TEXT,                      
    program TEXT NOT NULL,
    home_province TEXT NOT NULL,
    GPA REAL CHECK (GPA BETWEEN 0.0 AND 4.0),  
    password TEXT NOT NULL                   
);


INSERT INTO students VALUES ('24002372', 'F', 2, 'None', 'Computer Science', 'Gauteng', 3.5, 'password'),
INSERT INTO students VALUES('23025102', 'F', 3, 'Dyslexia', 'Political Science', 'Limpopo', 3.2, 'password'),
INSERT INTO students VALUES('24001435', 'M', 5, 'Blindness', 'BED in Foundation Phase', 'KwaZulu-Natal', 4.0, 'password'),
INSERT INTO students VALUES('24037121', 'M', 1, 'None', 'Environmental Science', 'KwaZulu-Natal', 2.5, 'password');


CREATE TABLE IF NOT EXISTS admin (
    email TEXT PRIMARY KEY,                  
    position TEXT NOT NULL,
    password TEXT NOT NULL,               
    CHECK (email LIKE '%@gmail.com' OR email LIKE '%@mvula.com')
);


INSERT INTO admin  VALUES('thabo@gmail.com', 'System Administrator', 'hashed_password_here'),
INSERT INTO admin  VALUES('lerato@mvula.com', 'Dean of Students', 'hashed_password_here'),
INSERT INTO admin  VALUES('thatego@mvula.com', 'Admission Dean', 'hashed_password_here'),
INSERT INTO admin  VALUES('vhulu@gmail.com', 'Housing Affairs', 'hashed_password_here'),
INSERT INTO admin  VALUES('sbongile@mvula.com', 'Finance', 'hashed_password_here');
