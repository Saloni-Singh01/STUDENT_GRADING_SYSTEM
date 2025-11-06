USE student_grading_system;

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
('John Doe', 'admin', 'scrypt:32768:8:1$gf2J3GrE58Yn81Cv$4ce90dfc99371c9b8ce95f4c937e71f482518b53c9fa7dc5ba4f0284516b91c303eaab980c4edc85d9929eb6d7285e1e4402186b05111456d58f7017b2689f21', 'admin@school.com');

-- Insert Students (Password for all: student123)
INSERT INTO students (name, roll_no, password, email, phone) VALUES
('Alice Johnson', 'STU001', 'scrypt:32768:8:1$DFNgehiUvF8azEOG$a4d9823b7f892c7f2ea8d52e88a5ceb4be798028d8801dff7640c1b1b37d504482bd40775dda85ff43833f09e00f42a5b5faee2d8d7d0688096b1a1288beba28', 'alice@student.com', '1234567890'),
('Bob Smith', 'STU002', 'scrypt:32768:8:1$DFNgehiUvF8azEOG$a4d9823b7f892c7f2ea8d52e88a5ceb4be798028d8801dff7640c1b1b37d504482bd40775dda85ff43833f09e00f42a5b5faee2d8d7d0688096b1a1288beba28', 'bob@student.com', '1234567891'),
('Charlie Brown', 'STU003', 'scrypt:32768:8:1$DFNgehiUvF8azEOG$a4d9823b7f892c7f2ea8d52e88a5ceb4be798028d8801dff7640c1b1b37d504482bd40775dda85ff43833f09e00f42a5b5faee2d8d7d0688096b1a1288beba28', 'charlie@student.com', '1234567892'),
('Diana Prince', 'STU004', 'scrypt:32768:8:1$DFNgehiUvF8azEOG$a4d9823b7f892c7f2ea8d52e88a5ceb4be798028d8801dff7640c1b1b37d504482bd40775dda85ff43833f09e00f42a5b5faee2d8d7d0688096b1a1288beba28', 'diana@student.com', '1234567893'),
('Eve Wilson', 'STU005', 'scrypt:32768:8:1$DFNgehiUvF8azEOG$a4d9823b7f892c7f2ea8d52e88a5ceb4be798028d8801dff7640c1b1b37d504482bd40775dda85ff43833f09e00f42a5b5faee2d8d7d0688096b1a1288beba28', 'eve@student.com', '1234567894');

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
