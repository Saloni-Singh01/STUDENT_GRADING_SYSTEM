from werkzeug.security import generate_password_hash

teacher_password = generate_password_hash('admin123')
student_password = generate_password_hash('student123')

print("Teacher Password Hash:")
print(teacher_password)
print("\nStudent Password Hash:")
print(student_password)