from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_mysqldb import MySQL
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)

# Configure MySQL
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '1234'
app.config['MYSQL_DB'] = 'student_grading_system'
app.secret_key = 'your_secret_key_here'

mysql = MySQL(app)

# Helper function to calculate grade and pass/fail status
def calculate_grade_and_status(marks):
    if marks >= 90:
        return 'A+', 'Pass'
    elif marks >= 80:
        return 'A', 'Pass'
    elif marks >= 70:
        return 'B+', 'Pass'
    elif marks >= 60:
        return 'B', 'Pass'
    elif marks >= 50:
        return 'C', 'Pass'
    elif marks >= 40:
        return 'D', 'Pass'
    else:
        return 'F', 'Fail'

# Home Page
@app.route('/')
def index():
    return render_template('index.html')

# Teacher Registration (Only for teachers)
@app.route('/teacher_register', methods=['GET', 'POST'])
def teacher_register():
    if request.method == 'POST':
        name = request.form['name']
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        registration_code = request.form['registration_code']
        
        # Validate registration code (security measure for teacher registration)
        if registration_code != 'TEACHER2024':  # Change this to your secret code
            flash('Invalid registration code! Contact administrator.', 'danger')
            return render_template('teacher_register.html')
        
        # Validation
        if password != confirm_password:
            flash('Passwords do not match!', 'danger')
            return render_template('teacher_register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long!', 'danger')
            return render_template('teacher_register.html')
        
        if len(username) < 4:
            flash('Username must be at least 4 characters long!', 'danger')
            return render_template('teacher_register.html')
        
        cur = mysql.connection.cursor()
        
        # Check if username already exists
        cur.execute("SELECT * FROM teachers WHERE username = %s", [username])
        if cur.fetchone():
            flash('Username already taken! Please choose a different username.', 'danger')
            cur.close()
            return render_template('teacher_register.html')
        
        # Check if email already exists
        cur.execute("SELECT * FROM teachers WHERE email = %s", [email])
        if cur.fetchone():
            flash('Email already registered! Please use a different email.', 'danger')
            cur.close()
            return render_template('teacher_register.html')
        
        # Hash password and insert
        hashed_password = generate_password_hash(password)
        cur.execute("""
            INSERT INTO teachers(name, username, password, email) 
            VALUES(%s, %s, %s, %s)
        """, (name, username, hashed_password, email))
        mysql.connection.commit()
        cur.close()
        
        flash('Registration successful! You can now login.', 'success')
        return redirect(url_for('teacher_login'))
    
    return render_template('teacher_register.html')

# Student Login
@app.route('/student_login', methods=['GET', 'POST'])
def student_login():
    if request.method == 'POST':
        roll_no = request.form['roll_no']
        password = request.form['password']
        
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM students WHERE roll_no = %s", [roll_no])
        student = cur.fetchone()
        cur.close()
        
        if student and check_password_hash(student[3], password):
            session['student_id'] = student[0]
            session['student_name'] = student[1]
            session['student_roll'] = student[2]
            flash('Login successful!', 'success')
            return redirect(url_for('student_dashboard'))
        else:
            flash('Invalid credentials! Please check your roll number and password.', 'danger')
    
    return render_template('student_login.html')

# Teacher Login
@app.route('/teacher_login', methods=['GET', 'POST'])
def teacher_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM teachers WHERE username = %s", [username])
        teacher = cur.fetchone()
        cur.close()
        
        if teacher and check_password_hash(teacher[3], password):
            session['teacher_id'] = teacher[0]
            session['teacher_name'] = teacher[1]
            flash('Welcome back, ' + teacher[1] + '!', 'success')
            return redirect(url_for('teacher_dashboard'))
        else:
            flash('Invalid credentials! Please check your username and password.', 'danger')
    
    return render_template('teacher_login.html')

# Student Dashboard
@app.route('/student_dashboard')
def student_dashboard():
    if 'student_id' not in session:
        flash('Please login first!', 'warning')
        return redirect(url_for('student_login'))
    
    cur = mysql.connection.cursor()
    
    # Get grades with subject details
    cur.execute("""
        SELECT s.subject_name, s.subject_code, g.marks, g.grade, g.status, g.remarks, s.credits
        FROM grades g 
        JOIN subjects s ON g.subject_id = s.subject_id 
        WHERE g.student_id = %s
        ORDER BY s.subject_name
    """, [session['student_id']])
    grades = cur.fetchall()
    
    # Calculate overall performance
    total_subjects = len(grades)
    total_marks = sum([grade[2] for grade in grades]) if grades else 0
    avg_marks = round(total_marks / total_subjects, 2) if total_subjects > 0 else 0
    passed_subjects = sum([1 for grade in grades if grade[4] == 'Pass'])
    failed_subjects = total_subjects - passed_subjects
    
    # Overall status
    if failed_subjects > 0:
        overall_status = 'Fail'
    elif avg_marks >= 60:
        overall_status = 'Pass with Distinction'
    else:
        overall_status = 'Pass'
    
    cur.close()
    
    return render_template('student_dashboard.html', 
                         grades=grades,
                         total_subjects=total_subjects,
                         avg_marks=avg_marks,
                         passed_subjects=passed_subjects,
                         failed_subjects=failed_subjects,
                         overall_status=overall_status)

# Teacher Dashboard
@app.route('/teacher_dashboard')
def teacher_dashboard():
    if 'teacher_id' not in session:
        flash('Please login first!', 'warning')
        return redirect(url_for('teacher_login'))
    
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM students ORDER BY roll_no")
    students = cur.fetchall()
    
    # Get statistics
    cur.execute("SELECT COUNT(*) FROM students")
    total_students = cur.fetchone()[0]
    
    cur.execute("SELECT COUNT(*) FROM subjects")
    total_subjects = cur.fetchone()[0]
    
    cur.close()
    
    return render_template('teacher_dashboard.html', 
                         students=students,
                         total_students=total_students,
                         total_subjects=total_subjects)

# Add Student (Teacher adds students with password)
@app.route('/add_student', methods=['GET', 'POST'])
def add_student():
    if 'teacher_id' not in session:
        flash('Please login first!', 'warning')
        return redirect(url_for('teacher_login'))
    
    if request.method == 'POST':
        name = request.form['name']
        roll_no = request.form['roll_no']
        email = request.form['email']
        phone = request.form.get('phone', '')
        password = request.form['password']
        
        # Validation
        if len(password) < 6:
            flash('Password must be at least 6 characters long!', 'danger')
            return render_template('add_student.html')
        
        cur = mysql.connection.cursor()
        
        # Check if roll number already exists
        cur.execute("SELECT * FROM students WHERE roll_no = %s", [roll_no])
        existing = cur.fetchone()
        
        if existing:
            flash('Roll number already exists! Please use a different roll number.', 'danger')
            cur.close()
            return render_template('add_student.html')
        
        # Check if email already exists
        cur.execute("SELECT * FROM students WHERE email = %s", [email])
        if cur.fetchone():
            flash('Email already registered! Please use a different email.', 'danger')
            cur.close()
            return render_template('add_student.html')
        
        # Hash password and insert
        hashed_password = generate_password_hash(password)
        cur.execute("""
            INSERT INTO students(name, roll_no, password, email, phone) 
            VALUES(%s, %s, %s, %s, %s)
        """, (name, roll_no, hashed_password, email, phone))
        mysql.connection.commit()
        cur.close()
        
        # Show success message with credentials
        flash(f'✅ Student added successfully! Credentials: Roll No: {roll_no}, Password: {password}', 'success')
        flash(f'⚠️ Please share these credentials with the student: Roll No: {roll_no}, Password: {password}', 'warning')
        return redirect(url_for('teacher_dashboard'))
    
    return render_template('add_student.html')

# Add/Update Grades
@app.route('/add_grades/<int:student_id>', methods=['GET', 'POST'])
def add_grades(student_id):
    if 'teacher_id' not in session:
        flash('Please login first!', 'warning')
        return redirect(url_for('teacher_login'))
    
    cur = mysql.connection.cursor()
    
    if request.method == 'POST':
        subject_id = request.form['subject_id']
        marks = int(request.form['marks'])
        remarks = request.form.get('remarks', '')
        
        # Calculate grade and status
        grade, status = calculate_grade_and_status(marks)
        
        # Check if grade already exists
        cur.execute("SELECT * FROM grades WHERE student_id = %s AND subject_id = %s", 
                   (student_id, subject_id))
        existing = cur.fetchone()
        
        if existing:
            cur.execute("""
                UPDATE grades 
                SET marks = %s, grade = %s, status = %s, remarks = %s
                WHERE student_id = %s AND subject_id = %s
            """, (marks, grade, status, remarks, student_id, subject_id))
            flash('Grades updated successfully!', 'success')
        else:
            cur.execute("""
                INSERT INTO grades(student_id, subject_id, marks, grade, status, remarks) 
                VALUES(%s, %s, %s, %s, %s, %s)
            """, (student_id, subject_id, marks, grade, status, remarks))
            flash('Grades added successfully!', 'success')
        
        mysql.connection.commit()
        cur.close()
        return redirect(url_for('view_grades', student_id=student_id))
    
    # Get all subjects
    cur.execute("SELECT * FROM subjects ORDER BY subject_name")
    subjects = cur.fetchall()
    
    # Get student details
    cur.execute("SELECT * FROM students WHERE student_id = %s", [student_id])
    student = cur.fetchone()
    
    # Get existing grades for this student
    cur.execute("""
        SELECT s.subject_name, g.marks, g.grade, g.status 
        FROM grades g 
        JOIN subjects s ON g.subject_id = s.subject_id 
        WHERE g.student_id = %s
    """, [student_id])
    existing_grades = cur.fetchall()
    
    cur.close()
    
    return render_template('add_grades.html', 
                         subjects=subjects, 
                         student=student,
                         existing_grades=existing_grades)

# View Grades (Teacher)
@app.route('/view_grades/<int:student_id>')
def view_grades(student_id):
    if 'teacher_id' not in session:
        flash('Please login first!', 'warning')
        return redirect(url_for('teacher_login'))
    
    cur = mysql.connection.cursor()
    
    # Get student details
    cur.execute("SELECT name, roll_no, email FROM students WHERE student_id = %s", [student_id])
    student = cur.fetchone()
    
    # Get grades
    cur.execute("""
        SELECT s.subject_name, s.subject_code, g.marks, g.grade, g.status, g.remarks, s.credits
        FROM grades g 
        JOIN subjects s ON g.subject_id = s.subject_id 
        WHERE g.student_id = %s
        ORDER BY s.subject_name
    """, [student_id])
    grades = cur.fetchall()
    
    # Calculate statistics
    total_subjects = len(grades)
    total_marks = sum([grade[2] for grade in grades]) if grades else 0
    avg_marks = round(total_marks / total_subjects, 2) if total_subjects > 0 else 0
    passed_subjects = sum([1 for grade in grades if grade[4] == 'Pass'])
    failed_subjects = total_subjects - passed_subjects
    
    cur.close()
    
    return render_template('view_grades.html', 
                         grades=grades, 
                         student=student,
                         student_id=student_id,
                         total_subjects=total_subjects,
                         avg_marks=avg_marks,
                         passed_subjects=passed_subjects,
                         failed_subjects=failed_subjects)

# Manage Subjects
@app.route('/manage_subjects', methods=['GET', 'POST'])
def manage_subjects():
    if 'teacher_id' not in session:
        flash('Please login first!', 'warning')
        return redirect(url_for('teacher_login'))
    
    cur = mysql.connection.cursor()
    
    if request.method == 'POST':
        subject_name = request.form['subject_name']
        subject_code = request.form['subject_code']
        credits = request.form['credits']
        
        cur.execute("""
            INSERT INTO subjects(subject_name, subject_code, credits) 
            VALUES(%s, %s, %s)
        """, (subject_name, subject_code, credits))
        mysql.connection.commit()
        flash('Subject added successfully!', 'success')
    
    cur.execute("SELECT * FROM subjects ORDER BY subject_name")
    subjects = cur.fetchall()
    cur.close()
    
    return render_template('manage_subjects.html', subjects=subjects)

# Delete Student
@app.route('/delete_student/<int:student_id>')
def delete_student(student_id):
    if 'teacher_id' not in session:
        flash('Please login first!', 'warning')
        return redirect(url_for('teacher_login'))
    
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM students WHERE student_id = %s", [student_id])
    mysql.connection.commit()
    cur.close()
    
    flash('Student deleted successfully!', 'success')
    return redirect(url_for('teacher_dashboard'))

# Logout
@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)