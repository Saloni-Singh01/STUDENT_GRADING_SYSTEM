"""
Complete Database Setup Script
Student Grading Management System
"""

from werkzeug.security import generate_password_hash

print("\n" + "=" * 80)
print(" " * 20 + "STUDENT GRADING SYSTEM - COMPLETE SETUP")
print("=" * 80)

# Generate password hashes
teacher_password = 'admin123'
student_password = 'student123'

teacher_hash = generate_password_hash(teacher_password)
student_hash = generate_password_hash(student_password)

print("\n✅ PASSWORD HASHES GENERATED\n")
print("Teacher Password Hash (for 'admin123'):")
print(teacher_hash)
print("\nStudent Password Hash (for 'student123'):")
print(student_hash)

print("\n" + "=" * 80)
print(" " * 25 + "COMPLETE SQL SCRIPT BELOW")
print("=" * 80)
print("\nCOPY EVERYTHING FROM 'USE student_grading_system;' TO THE END\n")
print("=" * 80 + "\n")

# Complete SQL script with actual hashes
sql_script = f"""USE student_grading_system;

-- Clear existing data
SET FOREIGN_KEY_CHECKS = 0;
DELETE FROM grades;
DELETE FROM students;
DELETE FROM teachers;
SET FOREIGN_KEY_CHECKS = 1;

-- Reset auto-increment
ALTER TABLE teachers AUTO_INCREMENT = 1;
ALTER TABLE students AUTO_INCREMENT = 1;
ALTER TABLE grades AUTO_INCREMENT = 1;

-- Insert Teacher (Username: admin, Password: admin123)
INSERT INTO teachers (name, username, password, email) VALUES 
('John Doe', 'admin', '{teacher_hash}', 'admin@school.com');

-- Insert Students (Password for all: student123)
INSERT INTO students (name, roll_no, password, email, phone) VALUES
('Alice Johnson', 'STU001', '{student_hash}', 'alice@student.com', '1234567890'),
('Bob Smith', 'STU002', '{student_hash}', 'bob@student.com', '1234567891'),
('Charlie Brown', 'STU003', '{student_hash}', 'charlie@student.com', '1234567892'),
('Diana Prince', 'STU004', '{student_hash}', 'diana@student.com', '1234567893'),
('Eve Wilson', 'STU005', '{student_hash}', 'eve@student.com', '1234567894');

-- Insert Sample Grades
INSERT INTO grades (student_id, subject_id, marks, grade, status, remarks) VALUES
(1, 1, 85, 'A', 'Pass', 'Excellent understanding of database concepts'),
(1, 2, 92, 'A+', 'Pass', 'Outstanding programming skills'),
(1, 3, 78, 'B+', 'Pass', 'Good web development skills'),
(1, 4, 88, 'A', 'Pass', 'Very good data structures knowledge'),
(2, 1, 76, 'B+', 'Pass', 'Good grasp of concepts'),
(2, 2, 88, 'A', 'Pass', 'Very good performance'),
(2, 3, 65, 'B', 'Pass', 'Satisfactory work'),
(3, 1, 55, 'C', 'Pass', 'Average performance'),
(3, 2, 35, 'F', 'Fail', 'Needs significant improvement'),
(3, 3, 48, 'D', 'Pass', 'Below average, needs more practice'),
(4, 1, 95, 'A+', 'Pass', 'Exceptional work'),
(4, 2, 91, 'A+', 'Pass', 'Outstanding performance'),
(4, 3, 87, 'A', 'Pass', 'Excellent work'),
(5, 1, 58, 'C', 'Pass', 'Average performance'),
(5, 2, 72, 'B+', 'Pass', 'Good improvement shown');

-- Verify the inserts
SELECT '========================================' as Status;
SELECT 'DATA INSERTED SUCCESSFULLY!' as Status;
SELECT '========================================' as Status;

SELECT 'TEACHERS TABLE:' as Info;
SELECT teacher_id, name, username, email FROM teachers;

SELECT 'STUDENTS TABLE:' as Info;
SELECT student_id, name, roll_no, email, phone FROM students;

SELECT 'GRADES COUNT:' as Info;
SELECT COUNT(*) as total_grades FROM grades;

SELECT '========================================' as Info;
SELECT 'LOGIN CREDENTIALS' as Info;
SELECT '========================================' as Info;
SELECT 'Teacher - Username: admin, Password: admin123' as Info;
SELECT 'Student - Roll No: STU001-STU005, Password: student123' as Info;
SELECT '========================================' as Info;
"""

print(sql_script)

print("\n" + "=" * 80)
print(" " * 30 + "HOW TO USE THIS SCRIPT")
print("=" * 80)

instructions = """
STEP 1: RUN THIS PYTHON SCRIPT
-------------------------------
python setup_database.py

(You just did this! ✓)


STEP 2: COPY THE SQL COMMANDS ABOVE
------------------------------------
- Copy everything from "USE student_grading_system;" to the end
- Make sure you copy the COMPLETE password hashes


STEP 3: RUN IN MYSQL
---------------------
Method A - Using MySQL Command Line:
    mysql -u root -p
    (paste the SQL commands)
    (press Enter)

Method B - Save to file and import:
    1. Save the SQL commands to a file: setup_data.sql
    2. Run: mysql -u root -p student_grading_system < setup_data.sql


STEP 4: VERIFY DATA WAS INSERTED
---------------------------------
mysql> USE student_grading_system;
mysql> SELECT username FROM teachers;
mysql> SELECT roll_no FROM students;

You should see:
- 1 teacher (username: admin)
- 5 students (STU001 to STU005)


STEP 5: TEST LOGIN
-------------------
Go to: http://127.0.0.1:5000

Teacher Login:
  Username: admin
  Password: admin123

Student Login:
  Roll No: STU001 (or STU002, STU003, STU004, STU005)
  Password: student123


TROUBLESHOOTING
---------------
If login still fails:

1. Check MySQL is running:
   - Windows: services.msc → MySQL80
   - Linux: sudo systemctl status mysql

2. Verify database connection in app.py:
   app.config['MYSQL_PASSWORD'] = 'your_actual_mysql_password'

3. Make sure database exists:
   mysql> SHOW DATABASES;
   (should show 'student_grading_system')

4. Check if data was inserted:
   mysql> SELECT COUNT(*) FROM teachers;
   (should show 1)
   
   mysql> SELECT COUNT(*) FROM students;
   (should show 5)

5. Verify password hashes are correct:
   mysql> SELECT LEFT(password, 30) FROM teachers;
   (should start with: pbkdf2:sha256:600000$...)
"""

print(instructions)

print("\n" + "=" * 80)
print("✅ SETUP SCRIPT COMPLETED!")
print("=" * 80)
print("\nNext steps:")
print("1. Copy the SQL commands above")
print("2. Paste them into MySQL")
print("3. Try logging in with the credentials shown")
print("=" * 80 + "\n")

# Also save to a file for convenience
try:
    with open('setup_data.sql', 'w', encoding='utf-8') as f:
        f.write(sql_script)
    print("✅ SQL commands also saved to: setup_data.sql")
    print("   You can import it with: mysql -u root -p student_grading_system < setup_data.sql")
    print("=" * 80 + "\n")
except Exception as e:
    print(f"Note: Could not save to file: {e}")
    print("=" * 80 + "\n")