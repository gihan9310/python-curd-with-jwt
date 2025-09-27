from models.student import Student
from config import db

def get_all_students():
    return Student.query.all()

def get_student_by_id(student_id):
    return Student.query.get(student_id)

def create_student(data):
    new_student = Student(name=data['name'], age=data['age'], grade=data['grade'])
    db.session.add(new_student)
    db.session.commit()
    return new_student

def update_student(student_id, data):
    student = Student.query.get(student_id)
    if not student:
        return None
    student.name = data.get('name', student.name)
    student.age = data.get('age', student.age)
    student.grade = data.get('grade', student.grade)
    db.session.commit()
    return student

def delete_student(student_id):
    student = Student.query.get(student_id)
    if not student:
        return None
    db.session.delete(student)
    db.session.commit()
    return student
