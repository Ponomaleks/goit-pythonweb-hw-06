from .db import session
from .models import Student, Group, Teacher, Subject, Grade
from sqlalchemy.exc import IntegrityError, SQLAlchemyError


def get_all_students():
    """Returns a list of all students in the database. (be careful with large datasets)"""
    return session.query(Student).all()


def get_all_groups():
    """Returns a list of all groups in the database. (be careful with large datasets)"""
    return session.query(Group).all()


def get_all_teachers():
    """Returns a list of all teachers in the database. (be careful with large datasets)"""
    return session.query(Teacher).all()


def get_all_subjects():
    """Returns a list of all subjects in the database. (be careful with large datasets)"""
    return session.query(Subject).all()


def get_all_grades():
    """Returns a list of all grades in the database. (be careful with large datasets)"""
    return session.query(Grade).all()


def get_student_by_id(student_id):
    return session.query(Student).filter(Student.id == student_id).first()


def get_student_by_email(email):
    return session.query(Student).filter(Student.email == email).first()


def find_students_by_name(name):
    return session.query(Student).filter(Student.fullname.ilike(f"%{name}%")).all()


def get_students_by_group_id(group_id):
    return session.query(Student).filter(Student.group_id == group_id).all()


def find_students_by_group_name(group_name):
    return session.query(Student).join(Group).filter(Group.name == group_name).all()


def get_student_grades(student_id):
    return session.query(Grade).filter(Grade.student_id == student_id).all()


def get_group_by_id(group_id):
    return session.query(Group).filter(Group.id == group_id).first()


def get_teacher_by_id(teacher_id):
    return session.query(Teacher).filter(Teacher.id == teacher_id).first()


def get_subject_by_id(subject_id):
    return session.query(Subject).filter(Subject.id == subject_id).first()


def get_grade_by_id(grade_id):
    return session.query(Grade).filter(Grade.id == grade_id).first()


def add_student(student_name, student_email, group_id):
    student = Student(fullname=student_name, email=student_email, group_id=group_id)
    try:
        session.add(student)
        session.commit()
        session.refresh(student)
        return student
    except IntegrityError:
        session.rollback()
        raise ValueError("Student with this email already exists.")
    except Exception as e:
        session.rollback()
        raise e


def add_group(group_name):
    group = Group(name=group_name)
    try:
        session.add(group)
        session.commit()
        session.refresh(group)
        return group
    except IntegrityError:
        session.rollback()
        raise ValueError("Group with this name already exists.")
    except Exception as e:
        session.rollback()
        raise e


def add_teacher(teacher_name, teacher_email):
    teacher = Teacher(fullname=teacher_name, email=teacher_email)
    try:
        session.add(teacher)
        session.commit()
        session.refresh(teacher)
        return teacher
    except IntegrityError:
        session.rollback()
        raise ValueError("Teacher with this email already exists.")
    except Exception as e:
        session.rollback()
        raise e


def add_subject(subject_name, teacher_id=None):
    subject = Subject(name=subject_name, teacher_id=teacher_id)
    try:
        session.add(subject)
        session.commit()
        session.refresh(subject)
        return subject
    except IntegrityError:
        session.rollback()
        raise ValueError("Subject with this name already exists.")
    except Exception as e:
        session.rollback()
        raise e


def add_grade(grade_value, student_id, subject_id):
    grade = Grade(student_id=student_id, subject_id=subject_id, grade=grade_value)
    try:
        session.add(grade)
        session.commit()
        session.refresh(grade)
        return grade
    except IntegrityError:
        session.rollback()
        raise ValueError("Invalid student_id or subject_id.")
    except Exception as e:
        session.rollback()
        raise e


def update_student(student_id, student_name=None, student_email=None, group_id=None):
    student = get_student_by_id(student_id)
    if not student:
        raise ValueError("Student not found.")
    if student_name is not None:
        student.fullname = student_name
    if student_email is not None:
        student.email = student_email
    if group_id is not None:
        student.group_id = group_id
    try:
        session.commit()
        session.refresh(student)
        return student
    except IntegrityError as e:
        session.rollback()
        if "email" in str(e.orig):
            raise ValueError("Student with this email already exists.")
        if "group_id" in str(e.orig):
            raise ValueError("The specified group does not exist.")
        raise ValueError("Data integrity violation.")
    except Exception as e:
        session.rollback()
        raise e


def update_group(group_id, group_name):
    group = get_group_by_id(group_id)
    if not group:
        raise ValueError("Group not found.")
    group.name = group_name
    try:
        session.commit()
        session.refresh(group)
        return group
    except IntegrityError:
        session.rollback()
        raise ValueError("Group with this name already exists.")
    except Exception as e:
        session.rollback()
        raise e


def update_teacher(teacher_id, teacher_name=None, teacher_email=None):
    teacher = get_teacher_by_id(teacher_id)
    if not teacher:
        raise ValueError("Teacher not found.")
    if teacher_name is not None:
        teacher.fullname = teacher_name
    if teacher_email is not None:
        teacher.email = teacher_email
    try:
        session.commit()
        session.refresh(teacher)
        return teacher
    except IntegrityError:
        session.rollback()
        raise ValueError("Teacher with this email already exists.")
    except Exception as e:
        session.rollback()
        raise e


def update_subject(subject_id, subject_name=None, teacher_id=None):
    subject = get_subject_by_id(subject_id)
    if not subject:
        raise ValueError("Subject not found.")
    if subject_name is not None:
        subject.name = subject_name
    if teacher_id is not None:
        subject.teacher_id = teacher_id
    try:
        session.commit()
        session.refresh(subject)
        return subject
    except IntegrityError as e:
        session.rollback()
        if "name" in str(e.orig):
            raise ValueError("Subject with this name already exists.")
        if "teacher_id" in str(e.orig):
            raise ValueError("The specified teacher does not exist.")
        raise ValueError("Data integrity violation.")
    except Exception as e:
        session.rollback()
        raise e


def update_grade(grade_id, grade_value=None, student_id=None, subject_id=None):
    grade = get_grade_by_id(grade_id)
    if not grade:
        raise ValueError("Grade not found.")
    if grade_value is not None:
        grade.grade = grade_value
    if student_id is not None:
        grade.student_id = student_id
    if subject_id is not None:
        grade.subject_id = subject_id
    try:
        session.commit()
        session.refresh(grade)
        return grade
    except IntegrityError as e:
        session.rollback()
        if "student_id" in str(e.orig):
            raise ValueError("The specified student does not exist.")
        if "subject_id" in str(e.orig):
            raise ValueError("The specified subject does not exist.")
        raise ValueError("Data integrity violation.")
    except Exception as e:
        session.rollback()
        raise e


def delete_record(model_class, record_id):
    record = session.query(model_class).filter(model_class.id == record_id).first()

    if not record:
        raise ValueError(f"{model_class.__name__} з ID {record_id} не знайдено.")

    try:
        session.delete(record)
        session.commit()
        return True
    except SQLAlchemyError as e:
        session.rollback()
        raise e


def delete_student(student_id):
    return delete_record(Student, student_id)


def delete_group(group_id):
    return delete_record(Group, group_id)


def delete_teacher(teacher_id):
    return delete_record(Teacher, teacher_id)


def delete_subject(subject_id):
    return delete_record(Subject, subject_id)


def delete_grade(grade_id):
    return delete_record(Grade, grade_id)
