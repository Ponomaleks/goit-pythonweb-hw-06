import sqlalchemy
from sqlalchemy import func, desc
from database.db import session
from database.models import Student, Grade, Group, Teacher, Subject


def select_1():
    "Знайти 5 студентів із найбільшим середнім балом з усіх предметів."
    result = (
        session.query(
            Student.fullname,
            func.round(func.avg(Grade.grade), 2).label("average_grade"),
        )
        .join(Grade)
        .group_by(Student.id)
        .order_by(desc("average_grade"))
        .limit(5)
        .all()
    )
    return result


def select_2(subject_name):
    "Знайти студента із найвищим середнім балом з певного предмета."
    result = (
        session.query(
            Student.fullname,
            func.round(func.avg(Grade.grade), 2).label("average_grade"),
        )
        .join(Grade)
        .join(Subject)
        .filter(Subject.name == subject_name)
        .group_by(Student.id)
        .order_by(desc("average_grade"))
        .first()
    )
    return result


def select_3(subject_name):
    "Знайти середній бал у групах з певного предмета."
    result = (
        session.query(
            Group.name,
            func.round(func.avg(Grade.grade), 2).label("average_grade"),
        )
        .select_from(Group)
        .join(Student)
        .join(Grade)
        .join(Subject)
        .filter(Subject.name == subject_name)
        .group_by(Group.id, Group.name)
        .all()
    )
    return result


def select_4():
    "Знайти середній бал на потоці (по всій таблиці оцінок)."
    result = session.query(func.round(func.avg(Grade.grade), 2)).scalar()
    return result


def select_5(teacher_id):
    "Знайти які курси читає певний викладач."
    result = (
        session.query(Subject.name).join(Teacher).filter(Teacher.id == teacher_id).all()
    )
    return result


def select_6(group_name):
    "Знайти список студентів у певній групі."
    result = (
        session.query(Student.fullname)
        .join(Group)
        .filter(Group.name == group_name)
        .all()
    )
    return result


def select_7(group_name, subject_name):
    "Знайти оцінки студентів у окремій групі з певного предмета."
    result = (
        session.query(Student.fullname, Grade.grade)
        .join(Group)
        .join(Grade)
        .join(Subject)
        .filter(Group.name == group_name, Subject.name == subject_name)
        .all()
    )
    return result


def select_8(teacher_id):
    "Знайти середній бал, який ставить певний викладач зі своїх предметів."
    result = func.round(
        session.query(func.avg(Grade.grade))
        .join(Subject)
        .join(Teacher)
        .filter(Teacher.id == teacher_id)
        .scalar(),
        2,
    )
    return result


def select_9(student_id):
    "Знайти список курсів, які відвідує певний студент."
    result = (
        session.query(Subject.name)
        .join(Grade)
        .join(Student)
        .filter(Student.id == student_id)
        .distinct()
        .all()
    )
    return result


def select_10(student_id, teacher_id):
    "Список курсів, які певному студенту читає певний викладач."
    result = (
        session.query(Subject.name)
        .join(Grade)
        .join(Student)
        .join(Teacher)
        .filter(Student.id == student_id, Teacher.id == teacher_id)
        .distinct()
        .all()
    )
    return result
