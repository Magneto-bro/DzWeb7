from sqlalchemy import select, func, desc
from sqlalchemy.orm import Session
from main import engine, Student, Magazine ,Group,Subject,Teacher

def select_1(session: Session):
    stmt = (
        select(
            Student.id,
            Student.name,
            func.round(func.avg(Magazine.assessments), 2).label("avg_grade")
        )
        .select_from(Student)
        .join(Magazine, Magazine.student_id == Student.id)
        .where(Magazine.assessments.isnot(None))
        .group_by(Student.id, Student.name)
        .order_by(desc("avg_grade"), Student.name.asc())
        .limit(5)
    )
    return session.execute(stmt).all() 

def select_2(session:Session):
    stmt =(
        select(
            Student.id,
            Student.name,
            func.round(func.avg(Magazine.assessments), 2).label("avg_grade")
    )

        .join(Magazine, Magazine.student_id == Student.id)
        .group_by(Student.id)
        .order_by(desc("avg_grade"))
        .limit(1)

    )
    return session.execute(stmt).all() 

def select_3(session:Session,subject_name:str):
    stmt =(
        select(
            Group.id,
            Group.name,
            func.round(func.avg(Magazine.assessments), 2).label("avg_grade")
    )
        .select_from(Group)
        .join(Student, Student.group_id == Group.id)
        .join(Magazine, Magazine.student_id == Student.id)
        .join(Subject,Subject.id == Magazine.subject_id)
        .where(Subject.name_subject ==subject_name)
        .group_by(Group.id, Group.name)
        .order_by("avg_grade")

    )
    return session.execute(stmt).all() 

def select_4(session:Session):
    stmt =(
        select(

            func.round(func.avg(Magazine.assessments), 2).label("avg_grade")
    )
        .select_from(Magazine)
        .where(Magazine.assessments.isnot(None))
   
    )
    avg = session.execute(stmt).scalar_one_or_none()
    return float(avg) if avg is not None else None

def select_5(session: Session,teacher_name):
    stmt = (
        select(Subject.name_subject)
        .join(Teacher,Subject.teacher_id == Teacher.id)
        .where(Teacher.name == teacher_name)
    )
    result =  session.execute(stmt).scalars().all()
    return result


def select_6(session: Session,group_name:str):
    stmt = (
        select(Student.name)
        .join(Group, Student.group_id == Group.id)
        .where(Group.name == group_name)
    )
    result =  session.execute(stmt).scalars().all()
    return result

def select_7(session:Session,subject_id:str,group_id):
    stmt =(
        select(
            Student.id,
            Student.name,
           Magazine.assessments,
           Magazine.data_assessments
    )
        .select_from(Student)
        .join(Group, Student.group_id == Group.id)
        .join(Magazine, Magazine.student_id == Student.id)
        .where(Group.id ==group_id,Magazine.student_id == subject_id)
        .order_by(Student.name.asc(),desc(Magazine.data_assessments))

    )
    return session.execute(stmt).all() 

def select_8(session:Session,teacher_name):
    stmt =(
        select(func.round(func.avg(Magazine.assessments), 2).label("avg_grade"))
        .select_from(Magazine)
        .join(Subject,Subject.id ==Magazine.subject_id)
        .join(Teacher,Teacher.id ==Subject.teacher_id)
        .where(Teacher.name ==teacher_name ,Magazine.assessments.isnot(None))
   
    )
    avg = session.execute(stmt).scalar_one_or_none()
    return float(avg) if avg is not None else None

def select_9(session: Session,student_name):
    stmt = (
        select(Subject.id, Subject.name_subject)
        .select_from(Subject)
        .join(Magazine, Magazine.subject_id == Subject.id)
        .join(Student, Student.id == Magazine.student_id)
        .where(Student.name == student_name)
        .distinct()
        .order_by(Subject.name_subject.asc())
    )
    return session.execute(stmt)


def select_10(session: Session,student_name,teacher_name):
    stmt = (
        select(Subject.id, Subject.name_subject)
        .select_from(Subject)
        .join(Magazine, Magazine.subject_id == Subject.id)
        .join(Student, Student.id == Magazine.student_id)
        .join(Teacher, Teacher.id == Subject.teacher_id)
        .where(Student.name == student_name, Teacher.name == teacher_name)
        .distinct()
        .order_by(Subject.name_subject.asc())
    )
    return session.execute(stmt)