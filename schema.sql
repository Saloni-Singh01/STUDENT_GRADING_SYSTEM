-- Create Database
CREATE DATABASE IF NOT EXISTS student_grading_system;
USE student_grading_system;

-- Teachers Table
CREATE TABLE teachers (
    teacher_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_username (username)
);

-- Students Table
CREATE TABLE students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    roll_no VARCHAR(20) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(15),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_roll_no (roll_no)
);

-- Subjects Table
CREATE TABLE subjects (
    subject_id INT AUTO_INCREMENT PRIMARY KEY,
    subject_name VARCHAR(100) NOT NULL,
    subject_code VARCHAR(20) UNIQUE NOT NULL,
    credits INT DEFAULT 3 CHECK (credits > 0 AND credits <= 6)
);

-- Grades Table
CREATE TABLE grades (
    grade_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    subject_id INT NOT NULL,
    marks INT CHECK (marks >= 0 AND marks <= 100),
    grade VARCHAR(5) NOT NULL,
    status ENUM('Pass', 'Fail') NOT NULL,
    remarks TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (subject_id) REFERENCES subjects(subject_id) ON DELETE CASCADE,
    UNIQUE KEY unique_student_subject (student_id, subject_id),
    INDEX idx_student (student_id),
    INDEX idx_subject (subject_id)
);

-- Insert Sample Subjects
INSERT INTO subjects (subject_name, subject_code, credits) VALUES
('Database Management Systems', 'DBMS101', 4),
('Python Programming', 'PY101', 3),
('Web Development', 'WEB101', 3),
('Data Structures', 'DS101', 4),
('Computer Networks', 'CN101', 3),
('Operating Systems', 'OS101', 4),
('Software Engineering', 'SE101', 3);

-- Create Views for Analytics

-- Student Performance View
CREATE VIEW student_performance AS
SELECT 
    s.student_id,
    s.name,
    s.roll_no,
    s.email,
    COUNT(g.grade_id) as total_subjects,
    ROUND(AVG(g.marks), 2) as average_marks,
    MIN(g.marks) as lowest_marks,
    MAX(g.marks) as highest_marks,
    SUM(CASE WHEN g.status = 'Pass' THEN 1 ELSE 0 END) as passed_subjects,
    SUM(CASE WHEN g.status = 'Fail' THEN 1 ELSE 0 END) as failed_subjects,
    CASE 
        WHEN SUM(CASE WHEN g.status = 'Fail' THEN 1 ELSE 0 END) > 0 THEN 'Fail'
        WHEN AVG(g.marks) >= 60 THEN 'Pass with Distinction'
        ELSE 'Pass'
    END as overall_status
FROM students s
LEFT JOIN grades g ON s.student_id = g.student_id
GROUP BY s.student_id, s.name, s.roll_no, s.email;

-- Subject-wise Performance View
CREATE VIEW subject_performance AS
SELECT 
    sub.subject_id,
    sub.subject_name,
    sub.subject_code,
    COUNT(g.grade_id) as total_students,
    ROUND(AVG(g.marks), 2) as average_marks,
    SUM(CASE WHEN g.status = 'Pass' THEN 1 ELSE 0 END) as passed_students,
    SUM(CASE WHEN g.status = 'Fail' THEN 1 ELSE 0 END) as failed_students,
    ROUND((SUM(CASE WHEN g.status = 'Pass' THEN 1 ELSE 0 END) / COUNT(g.grade_id)) * 100, 2) as pass_percentage
FROM subjects sub
LEFT JOIN grades g ON sub.subject_id = g.subject_id
GROUP BY sub.subject_id, sub.subject_name, sub.subject_code;

-- Create Stored Procedures

-- Procedure to Calculate Grade and Status
DELIMITER //
CREATE PROCEDURE CalculateGradeAndStatus(
    IN student_marks INT, 
    OUT calculated_grade VARCHAR(5),
    OUT pass_status VARCHAR(10)
)
BEGIN
    IF student_marks >= 90 THEN
        SET calculated_grade = 'A+';
        SET pass_status = 'Pass';
    ELSEIF student_marks >= 80 THEN
        SET calculated_grade = 'A';
        SET pass_status = 'Pass';
    ELSEIF student_marks >= 70 THEN
        SET calculated_grade = 'B+';
        SET pass_status = 'Pass';
    ELSEIF student_marks >= 60 THEN
        SET calculated_grade = 'B';
        SET pass_status = 'Pass';
    ELSEIF student_marks >= 50 THEN
        SET calculated_grade = 'C';
        SET pass_status = 'Pass';
    ELSEIF student_marks >= 40 THEN
        SET calculated_grade = 'D';
        SET pass_status = 'Pass';
    ELSE
        SET calculated_grade = 'F';
        SET pass_status = 'Fail';
    END IF;
END //

-- Procedure to Get Student Report
CREATE PROCEDURE GetStudentReport(IN input_student_id INT)
BEGIN
    SELECT 
        s.name,
        s.roll_no,
        sub.subject_name,
        sub.subject_code,
        g.marks,
        g.grade,
        g.status,
        g.remarks
    FROM students s
    JOIN grades g ON s.student_id = g.student_id
    JOIN subjects sub ON g.subject_id = sub.subject_id
    WHERE s.student_id = input_student_id
    ORDER BY sub.subject_name;
END //

DELIMITER ;

-- Create Triggers

-- Trigger to automatically update timestamp
DELIMITER //
CREATE TRIGGER before_grade_update
BEFORE UPDATE ON grades
FOR EACH ROW
BEGIN
    SET NEW.updated_at = CURRENT_TIMESTAMP;
END //

-- Trigger to validate marks
CREATE TRIGGER before_grade_insert
BEFORE INSERT ON grades
FOR EACH ROW
BEGIN
    IF NEW.marks < 0 OR NEW.marks > 100 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Marks must be between 0 and 100';
    END IF;
END //

DELIMITER ;

-- Sample Data (You need to generate password hashes first)

-- Note: Run the generate_passwords.py script first to get hashed passwords
-- Then replace 'HASHED_PASSWORD_HERE' with actual hashed passwords

-- Insert Sample Teacher
-- INSERT INTO teachers (name, username, password, email) VALUES 
-- ('John Doe', 'admin', 'HASHED_PASSWORD_HERE', 'admin@school.com');

-- Insert Sample Students
-- INSERT INTO students (name, roll_no, password, email, phone) VALUES
-- ('Alice Johnson', 'STU001', 'HASHED_PASSWORD_HERE', 'alice@student.com', '1234567890'),
-- ('Bob Smith', 'STU002', 'HASHED_PASSWORD_HERE', 'bob@student.com', '1234567891'),
-- ('Charlie Brown', 'STU003', 'HASHED_PASSWORD_HERE', 'charlie@student.com', '1234567892'),
-- ('Diana Prince', 'STU004', 'HASHED_PASSWORD_HERE', 'diana@student.com', '1234567893'),
-- ('Eve Wilson', 'STU005', 'HASHED_PASSWORD_HERE', 'eve@student.com', '1234567894');

-- Insert Sample Grades (after students are added)
-- INSERT INTO grades (student_id, subject_id, marks, grade, status, remarks) VALUES
-- (1, 1, 85, 'A', 'Pass', 'Excellent understanding of database concepts'),
-- (1, 2, 92, 'A+', 'Pass', 'Outstanding programming skills'),
-- (1, 3, 78, 'B+', 'Pass', 'Good web development skills'),
-- (2, 1, 76, 'B+', 'Pass', 'Good grasp of concepts'),
-- (2, 2, 88, 'A', 'Pass', 'Very good performance'),
-- (2, 3, 45, 'D', 'Pass', 'Needs more practice'),
-- (3, 1, 65, 'B', 'Pass', 'Satisfactory performance'),
-- (3, 2, 35, 'F', 'Fail', 'Needs significant improvement'),
-- (4, 1, 95, 'A+', 'Pass', 'Exceptional work'),
-- (5, 1, 58, 'C', 'Pass', 'Average performance');

-- Grant necessary privileges
GRANT SELECT, INSERT, UPDATE, DELETE ON student_grading_system.* TO 'root'@'localhost';