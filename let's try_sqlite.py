import sqlite3 # Подключение к библиотеке
from hmac import new

# Подключение к базе данных
conn  = sqlite3.connect("new_lab")   # Создает базу new_lab
cursor = conn.cursor() # conn - это соедение с базой|   cursor - это инструмент через который ты отправляешь  SQL команды



# Создание таблицы


def create_table():
    cursor.execute(""""
    CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        year INTEGER NOT NULL
    )     
    """)
    create_table()
conn.commit()

books = [
    ("История Казахстана", "Айтаматов ", 1999),
    ("Сумерки ", "Алтынбек", 2000),
    ("Всемирная история", "Талай", 2001),
    ("Наруто","Япония ", 2019 ),
    ("Саске", "Китай ", 2019)

]

def insert_books():
    cursor.execute(
        "INSERT INTO books(title,author, year) VALUES (?,?,?)",
        books
    )
    conn.commit()

def show_all():
    cursor.execute("SELECT * FROM books")
    for book in cursor.fetchall():
        print(book)

    conn.commit()