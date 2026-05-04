# 1
# Посчитать количество студентов каждого возраста
# и отсортировать по возрасту

# 2
# Подсчитать количество студентов для каждого имени
# и отсортировать по количеству (от большего к меньшему)

# 3
# В таблице products:
# посчитать, сколько товаров с каждой ценой
# и отсортировать по цене

# 4
# Посчитать средний возраст студентов для каждого возраста
# и отсортировать по возрасту



import sqlite3



conn = sqlite3.connect("task_of_student.db")
cursor = conn.cursor()


def create_table():
    cursor.execute(""" 
        CREATE TABLE IF NOT EXISTS student(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER 
         
        )
        """)



def insert_student(name, age ):
    cursor.execute("""
        INSERT INTO student (name, age )  VALUES (?, ?)
    """,(name,age ))
    conn.commit()


def sort_date():
    cursor.execute("""
        SELECT age, COUNT (*)
        FROM student  
        GROUP BY age
        ORDER BY age  
        
        
    """)
    rows = cursor.fetchall()
    for row in rows:
        print(row)



    print("# Посчитать количество студентов каждого возраста")
    print(" отсортировать по возрасту")


