import sqlite3

# Connect to database (creates file automatically if not exists)
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    branch TEXT NOT NULL,
    marks INTEGER
)
""")

conn.commit()

def add_student():
    id = int(input("Enter ID: "))
    name = input("Enter Name: ")
    branch = input("Enter Branch: ")
    marks = int(input("Enter Marks: "))

    cursor.execute("INSERT INTO students VALUES (?, ?, ?, ?)", 
                   (id, name, branch, marks))
    conn.commit()
    print("Student added successfully!")    
def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    for row in rows:
        print(row)


def update_student():
    id = int(input("Enter ID to update: "))
    new_marks = int(input("Enter new marks: "))

    cursor.execute("UPDATE students SET marks=? WHERE id=?", 
                   (new_marks, id))
    conn.commit()

    print("Student updated successfully!")

def delete_student():
    id = int(input("Enter ID to delete: "))

    cursor.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()

    print("Student deleted successfully!")
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.")

conn.close()

