import random
from datetime import datetime, date
from faker import Faker
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.models import Base, Group, Student, Teacher, Subject, Grade

fake = Faker('uk_UA')

engine = create_engine('postgresql://postgres:mysecretpassword@127.0.0.1:5455/postgres', echo=False)

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

def seed_data():
    try:
        session.query(Grade).delete()
        session.query(Subject).delete()
        session.query(Student).delete()
        session.query(Teacher).delete()
        session.query(Group).delete()
        session.commit()
    except Exception:
        session.rollback()

    groups = [Group(name=f"Group {['A', 'B', 'C'][i]}") for i in range(3)]
    session.add_all(groups)
    session.commit()

    teachers = [Teacher(fullname=fake.name()) for _ in range(random.randint(3, 5))]
    session.add_all(teachers)
    session.commit()
    subject_names = [
        "Mathematics", "Programming", "Databases", 
        "Web Development", "Physics", "History", 
        "English", "Algorithms"
    ]
    selected_subjects = random.sample(subject_names, random.randint(5, 8))
    subjects = [
        Subject(name=name, teacher_id=random.choice(teachers).id) 
        for name in selected_subjects
    ]
    session.add_all(subjects)
    session.commit()

    students = [
        Student(fullname=fake.name(), group_id=random.choice(groups).id) 
        for _ in range(random.randint(30, 50))
    ]
    session.add_all(students)
    session.commit()

    grades = []
    for student in students:
        num_grades = random.randint(5, 20) 
        for _ in range(num_grades):
            grade_date = fake.date_between(start_date='-1y', end_date='today')
            grade = Grade(
                grade=random.randint(1, 12),
                grade_date=grade_date,
                student_id=student.id,
                subject_id=random.choice(subjects).id
            )
            grades.append(grade)
            
    session.add_all(grades)
    session.commit()
    print("Database populated successfully!")

if __name__ == '__main__':
    seed_data()
