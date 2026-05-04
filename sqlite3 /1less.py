
import  sqlite3


conn = sqlite3.connect("lab.db")
cursor = conn.cursor()


def create_table():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        title TEXT  NOT NULL,
        author TEXT NOT NULL,
        year INTEGER  NOT NULL
         )
            """)
create_table()


def insert_books():
    cursor.executemany("""
        INSERT INTO books ( title, author, year) VALUES (?,?,?)
    """, [
        ("История Казахстана", "Айтматов",1999),
        ("Аватар", "Assyl", 2021),
        ("Всемирная История ", " Аскар", 2015),
        ("История Казахстана1", "Айтматов", 2018),
        ("Аватар1", "Assyl", 2021),
        ("Всемирная История1 ", " Аскар", 2019),




        ])
    conn.commit()
# insert_books()


def show_books():
    cursor.execute("""
        SELECT title, author, year FROM books
    """)
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    print("\nВск книги которые у нас есть\n ")
show_books()


def sort_data():
    cursor.execute("""
        SELECT * FROM books WHERE year > 2015 
    """)
    conn.commit()
    print("\nВсе книги до 2015 года: \n ")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

# sort_data()

def change_author():
    cursor.execute("""
        UPDATE books SET author = ? WHERE title = ?
        """,("Bekzat.R","Страник" ))
    conn.commit()
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    conn.commit()
change_author()