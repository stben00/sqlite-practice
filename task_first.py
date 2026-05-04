# import sqlite3
#
# from all_lesson.less17 import insert_user
#
# # Создать базу данных с с 3тудентами и их оценками заполнить 3мя записями
# #  1. изменить оценку студенту
# #  2. удалить студента
#
# conn = sqlite3.connect("t.first.db")   # создает или подключается к базе
# cursor = conn.cursor()
#
#
# def create_table():
#     cursor.execute("""
#         CREATE TABLE IF NOT EXISTS student(
#             id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
#             student_name TEXT NOT NULL,
#             greats INTEGER  NOT NULL
#
#         )
#     """)
#     conn.commit()
#
# def insert_student(student):
#     cursor.executemany("""
#     INSERT INTO sudent_name (student_name, greats) VALUE (?,?,?),
#     """,(student,))
#
#     conn.commit()
# #
# # def update_users(password,username,email):
# #     cursor.execute("""
# #     UPDATE users SET password = ? WHERE username = ? AND email = ?
# #     """,(password,username,email)) #UPDATE обновитт все записи с заданым username
# #     conn.commit()
#
# def update_greats(student_name,greate):
#     cursor.execute("""
#     UPDATE student FROM SET sudent_name = ? WHERE greate = ?
#     """,(student_name,greate ))
#     conn.commit()()
# # def delete_users(email):
# #     cursor.execute("""
# #     DELETE FROM users WHERE email = ?
# #     """,(email, ))
# def delete_student(student_name,:
#     cursor.execute("""
#     DELETE FROM  WHERE student_name = ?
#     """,(student_name, ))
#
# # create_table()
# insert_user()[
#     ("ben", "bekzat", "0909"),
#     ("ben", "Ben2", "8989"),
#     ("Bekzat", "Bekzat123", "5678")
# create_table()


import sqlite3

# Создать базу данных со студентами и их оценками
# 1. изменить оценку студенту
# 2. удалить студента

conn = sqlite3.connect("first.db")
cursor = conn.cursor()


def create_table():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            grade INTEGER NOT NULL
        )
    """)
    conn.commit()


def insert_students(students):
    cursor.executemany("""
        INSERT INTO student (student_name, grade) VALUES (?, ?)
    """, students)
    conn.commit()


def change_grade(new_grade, student_name):
    cursor.execute("""
        UPDATE student
        SET grade = ?
        WHERE student_name = ?
    """, (new_grade, student_name))
    conn.commit()


def delete_student(student_name):
    cursor.execute("""
        DELETE FROM student
        WHERE student_name = ?
    """, (student_name,))
    conn.commit()


def show_students():
    cursor.execute("SELECT * FROM student")
    rows = cursor.fetchall()
    for row in rows:
        print(row)


create_table()

insert_students([
    ("Ben", 5),
    ("Ali", 4),
    ("Bekzat", 3)
])

change_grade(10, "Ali")
delete_student("Bekzat")

show_students()

conn.close()