import sqlite3
import hashlib


conn = sqlite3.connect('university.db')
cursor = conn.cursor()

def hash_password(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    studentNo TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    gender TEXT CHECK (gender IN ('M','F')) NOT NULL,
    academic_year INTEGER CHECK (academic_year BETWEEN 1 AND 6) NOT NULL,
    special_needs TEXT,
    program TEXT NOT NULL,
    home_province TEXT NOT NULL,
    GPA REAL CHECK (GPA BETWEEN 0.0 AND 4.0),
    password TEXT NOT NULL
)
''')


cursor.execute('''
CREATE TABLE IF NOT EXISTS admin (
    email TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    position TEXT NOT NULL,
    password TEXT NOT NULL,
    CHECK (email LIKE '%@gmail.com' OR email LIKE '%@mvula.com')
)
''')


students = [
    ('24002372', 'Katlego', 'F', 2, 'None', 'Computer Science', 'Gauteng', 3.5, 'password123'),
    ('23025102', 'Ntando', 'F', 3, 'Dyslexia', 'Engineering', 'Limpopo', 3.2, 'mypassword')
]

for s in students:
    studentNo, name, gender, year, special, program, province, gpa, pwd = s
    hashed_pwd = hash_password(pwd)
    cursor.execute('''
        INSERT OR REPLACE INTO students
        (studentNo, name, gender, academic_year, special_needs, program, home_province, GPA, password)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (studentNo, name, gender, year, special, program, province, gpa, hashed_pwd))


admins = [
    ('thabo@gmail.com', 'Thabo', 'System Administrator', 'adminpass'),
    ('lerato@mvula.com', 'Lerato', 'Dean of Students', 'leratopass')
]

for a in admins:
    email, name, position, pwd = a
    hashed_pwd = hash_password(pwd)
    cursor.execute('''
        INSERT OR REPLACE INTO admin
        (email, name, position, password)
        VALUES (?, ?, ?, ?)
    ''', (email, name, position, hashed_pwd))

conn.commit()
conn.close()
print("Database created and sample records inserted!")
