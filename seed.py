import random
from faker import Faker
from database.db import session
from database.repository import (
    add_group,
    add_teacher,
    add_subject,
    add_student,
    add_grade,
)

fake = Faker()


def fill_data():
    # 1. Create groups
    groups = []
    for name in ["Group A", "Group B", "Group C"]:
        groups.append(add_group(name))

    # 2. Create teachers
    teachers = []
    for _ in range(5):
        teachers.append(add_teacher(fake.name(), fake.email()))

    # 3. Create subjects and assign them to teachers
    subjects_names = [
        "Mathematics",
        "Physics",
        "Chemistry",
        "Biology",
        "History",
        "Literature",
    ]
    subjects = []
    for name in subjects_names:
        teacher = random.choice(teachers)
        subjects.append(add_subject(name, teacher.id))

    # 4. Create students and assign them to groups
    for _ in range(40):
        group = random.choice(groups)
        student = add_student(fake.name(), fake.email(), group.id)

        # 5. Assign random grades to students for random subjects
        for _ in range(random.randint(10, 20)):
            subject = random.choice(subjects)
            grade_value = random.randint(1, 12)
            add_grade(grade_value, student.id, subject.id)


if __name__ == "__main__":
    try:
        fill_data()
        print("The database has been successfully filled with sample data.")
    except Exception as e:
        print(f"Something went wrong while filling the database: {e}")
    finally:
        session.close()
