from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3
from flask_bcrypt import Bcrypt

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Replace with a strong secret key
bcrypt = Bcrypt(app)

DATABASE = 'university.db'  # Path to your SQLite database

# -----------------------------
# Helper function to connect to database
# -----------------------------
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

# -----------------------------
# Home page
# -----------------------------
@app.route('/')
def home():
    return render_template('index.html')  # Your homepage HTML

# -----------------------------
# Student login
# -----------------------------
@app.route('/student_login', methods=['GET', 'POST'])
def student_login():
    if request.method == 'POST':
        student_no = request.form['studentNo']
        password = request.form['password']

        conn = get_db_connection()
        student = conn.execute('SELECT * FROM students WHERE student_number = ?', (student_no,)).fetchone()
        conn.close()

        if student:
            # Check hashed password
            if bcrypt.check_password_hash(student['password'], password):
                session['student'] = student['name']
                return f"Welcome student {student['name']}!"
            else:
                flash('Incorrect password')
        else:
            flash('Student not found')
    return render_template('student_login.html')

# -----------------------------
# Admin login
# -----------------------------
@app.route('/admin_login', me_)