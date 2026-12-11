'''
Student Database (SQLite CRUD)

- Connect to a SQLite database file: students.db
- Create a students table: id, name, address, age
- 4 functions:
    - add_student(name, address, age)        -> Create
    - search_student(name)                   -> Read
    - update_student(id, name, address, age) -> Update
    - delete_student(id)                     -> Delete
- conn.commit() after every insert, update and delete
- Menu: loop + input() + if/elif to pick an action
- Close the connection when the user quits
'''

import sqlite3

conn = sqlite3.connect("students.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS students (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT NOT NULL,
               address TEXT,
               age INTEGER
               )""")


def add_student(name, address, age):
    cur.execute("INSERT INTO students (name, address, age) VALUES (?, ?, ?)", (name, address, age))
    conn.commit()
    print(f"Added {name}")


def search_student(name):
    cur.execute("SELECT * FROM students WHERE name LIKE ?", ("%" + name + "%",))
    rows = cur.fetchall()
    if rows:
        for row in rows:
            print(row)
    else:
        print("No student found")


def update_student(student_id, name, address, age):
    cur.execute("UPDATE students SET name = ?, address = ?, age = ? WHERE id = ?", (name, address, age, student_id))
    conn.commit()
    if cur.rowcount == 0:
        print("No student with that ID")
    else:
        print(f"Updated student {student_id}")


def delete_student(student_id):
    cur.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    if cur.rowcount == 0:
        print("No student with that ID")
    else:
        print(f"Deleted student {student_id}")


while True:
    print("\n1. Add  2. Search  3. Update  4. Delete  5. Quit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        address = input("Address: ")
        age = int(input("Age: "))
        add_student(name, address, age)
    elif choice == "2":
        name = input("Search name: ")
        search_student(name)
    elif choice == "3":
        student_id = int(input("Student ID: "))
        name = input("New name: ")
        address = input("New address: ")
        age = int(input("New age: "))
        update_student(student_id, name, address, age)
    elif choice == "4":
        student_id = int(input("Student ID: "))
        delete_student(student_id)
    elif choice == "5":
        break
    else:
        print("Invalid choice")

conn.close()
print("Bye!")
