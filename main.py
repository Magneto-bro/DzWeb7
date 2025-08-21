from sqlalchemy import create_engine ,Table,Column,Integer,String,ForeignKey , MetaData, DateTime,func
from sqlalchemy.orm import declarative_base, relationship
engine = create_engine('sqlite:///memorys.db', echo=True)
Base = declarative_base()

class Group(Base):
    __tablename__ = "groups"
    id = Column(Integer, primary_key=True)
    name = Column(String)
class Student (Base):
    __tablename__ = "students"
    id = Column(Integer,primary_key=True)
    name = Column(String)
    group_id = Column(Integer,ForeignKey("groups.id"))
class Teacher(Base):
    __tablename__ = "teachers"
    id = Column(Integer,primary_key=True)
    name = Column(String)

class Subject(Base):
    __tablename__ = "subjects"
    id = Column(Integer, primary_key=True)
    name_subject = Column(String, unique=True)
    teacher_id = Column(Integer, ForeignKey("teachers.id", ondelete="SET NULL"))

class Magazine(Base):
    __tablename__ = "magazine"
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    subject_id = Column(Integer, ForeignKey("subjects.id"))
    data_assessments = Column(DateTime, nullable=False, server_default=func.datetime('now', "localtime"))
    assessments = Column(Integer)