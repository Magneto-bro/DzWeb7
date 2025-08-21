from sqlalchemy.orm import sessionmaker
from main import engine, Base, Student, Group, Teacher, Subject, Magazine

import random
from datetime import datetime, timedelta
from faker import Faker

n_subject = [
    "Математика", "Фізика", "Інформатика", "Історія",
    "Українська мова", "Англійська", "Біологія", "Геометрія"
]
fake = Faker('uk_UA')

Session = sessionmaker(bind=engine)
session = Session()

session.query(Magazine).delete()
session.query(Student).delete()
session.query(Subject).delete()
session.query(Teacher).delete()
session.query(Group).delete()
session.commit()

groups = [Group(name="ФК-11"), Group(name="ФК-12"), Group(name="КН-21")]
session.add_all(groups)
session.commit()

teachers = [Teacher(name=fake.name()) for _ in range(4)]
session.add_all(teachers)
session.commit()

subjects = [Subject(
    name_subject=subj_name,
    teacher_id=random.choice(teachers).id
) for subj_name in random.sample(n_subject, 8)]
session.add_all(subjects)
session.commit()

students = [Student(name=fake.name(),group_id = random.choice(groups).id) for _ in range(44)]
session.add_all(students)
session.commit()

for student in students:
    for subj  in random.sample(subjects , k=5):
        magazine = Magazine(
            student_id = student.id,
            subject_id = subj.id,
            data_assessments = datetime.now()-timedelta(days=random.randint(0,90)),
            assessments=random.randint(1, 12)  
        )
        session.add(magazine)
session.commit()
print('Готово')