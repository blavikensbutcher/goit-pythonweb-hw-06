from sqlalchemy import func, desc
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

from src.models import Student, Grade, Subject, Teacher, Group

engine = create_engine('postgresql://postgres:mysecretpassword@127.0.0.1:5455/postgres', echo=False)
Session = sessionmaker(bind=engine)
session = Session()

def select_1():
    return session.query(
        Student.fullname, 
        func.round(func.avg(Grade.grade), 2).label('avg_grade')
    ).join(Grade).group_by(Student.id).order_by(desc('avg_grade')).limit(5).all()

def select_2(subject_name):
    return session.query(
        Student.fullname, 
        func.round(func.avg(Grade.grade), 2).label('avg_grade')
    ).join(Grade).join(Subject).filter(Subject.name == subject_name).group_by(Student.id).order_by(desc('avg_grade')).first()

def select_3(subject_name):
    return session.query(
        Group.name, 
        func.round(func.avg(Grade.grade), 2).label('avg_grade')
    ).select_from(Group).join(Student).join(Grade).join(Subject).filter(Subject.name == subject_name).group_by(Group.name).all()

def select_4():
    return session.query(
        func.round(func.avg(Grade.grade), 2).label('avg_grade')
    ).scalar()

def select_5(teacher_name):
    return session.query(
        Subject.name
    ).join(Teacher).filter(Teacher.fullname == teacher_name).all()

def select_6(group_name):
    return session.query(
        Student.fullname
    ).join(Group).filter(Group.name == group_name).all()

def select_7(group_name, subject_name):
    return session.query(
        Student.fullname,
        Grade.grade
    ).join(Group).join(Grade).join(Subject).filter(
        Group.name == group_name,
        Subject.name == subject_name
    ).all()

def select_8(teacher_name):
    return session.query(
        func.round(func.avg(Grade.grade), 2).label('avg_grade')
    ).select_from(Grade).join(Subject).join(Teacher).filter(Teacher.fullname == teacher_name).scalar()

def select_9(student_name):
    return session.query(
        Subject.name
    ).select_from(Subject).join(Grade).join(Student).filter(Student.fullname == student_name).group_by(Subject.id).all()

def select_10(student_name, teacher_name):
    return session.query(
        Subject.name
    ).select_from(Subject).join(Grade).join(Student).join(Teacher, Subject.teacher_id == Teacher.id).filter(
        Student.fullname == student_name,
        Teacher.fullname == teacher_name
    ).group_by(Subject.id).all()

if __name__ == '__main__':
    print("Select 1 (Top 5 students):", select_1())
    print("Select 2 (Top student in Mathematics):", select_2("Mathematics"))
    print("Select 3 (Avg grade by group in Mathematics):", select_3("Mathematics"))
    print("Select 4 (Overall avg grade):", select_4())
