# main.py
from database.db import session
from database.models import Student
from database.models import Group, Teacher, Subject, Grade
from seed import fill_data
import my_select as select
import time


def run_analytics():
    print("\n--- АНАЛІТИЧНІ ЗВІТИ ---")

    print("\n1. Топ 5 студентів за середнім балом:")
    print(select.select_1())

    student = session.query(Student).first()
    subject = session.query(Subject).first()
    teacher = session.query(Teacher).first()
    group = session.query(Group).first()

    if subject:
        print(f"\n2. Найкращий студент з предмета '{subject.name}':")
        print(select.select_2(subject.name))

        print(f"\n3. Середній бал у групах з предмета '{subject.name}':")
        print(select.select_3(subject.name))

    print("\n4. Середній бал на потоці:")
    print(select.select_4())

    if teacher:
        print(f"\n5. Курси, які читає {teacher.fullname}:")
        subjects = select.select_5(teacher.id)
        print([s[0] for s in subjects])

    if group:
        print(f"\n6. Студенти групи {group.name}:")
        students = select.select_6(group.name)
        print([s[0] for s in students])

    if group and subject:
        print(f"\n7. Оцінки студентів у групі {group.name} з предмета {subject.name}:")
        print(select.select_7(group.name, subject.name))

    if teacher:
        print(f"\n8. Середній бал викладаач {teacher.fullname} зі своїх предметів:")
        print(select.select_8(teacher.id))

    if student:
        print(f"\n9. Список курсів, які відвідує {student.fullname}")
        subjects = select.select_9(student.id)
        print([s[0] for s in subjects])

    if student and teacher:
        print(
            f"\n10. Предмети, які студенту {student.fullname} читає викладач {teacher.fullname}:"
        )
        subjects = select.select_10(student.id, teacher.id)
        print([s[0] for s in subjects])


def bootstrap():
    print("Checking database state...")
    # Перевіряємо, чи є вже студенти в базі
    student_exists = session.query(Student).first()

    if not student_exists:
        print("Database is empty. Starting seeding process...")
        fill_data()
        print("Seeding completed successfully!")
    else:
        print("Database already has data. Skipping seed.")

    run_analytics()


if __name__ == "__main__":
    try:
        bootstrap()
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        while True:
            time.sleep(100)
