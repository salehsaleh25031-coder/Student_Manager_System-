import sqlite3


class Database:
    def __init__(self, db_name = "test.db"):
        self.con = sqlite3.connect(db_name)
        self.cursor = self.con.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS Students (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                Name    TEXT NOT NULL,
                Age     INTEGER,
                Grade   TEXT
            )
        """)
        self.con.commit()

    def execute(self, query, params = ()):
        self.cursor.execute(query, params)
        self.con.commit()

    def fetchall(self, query, params = ()):
        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def close(self):
        self.con.close()



class Student:
    def __init__(self, db: Database):
        self.db = db

    def add(self, name, age, grade):
        self.db.execute("INSERT INTO Students (Name, Age, Grade) VALUES (?, ?, ?)", (name, age, grade))
        print("Student added successfully!") 

    def view_all(self):
        rows = self.db.fetchall("SELECT * FROM Students")
        print("\n Student List:")
        if not rows:
            print("  No students found.")
        for row in rows:
            print(f"  ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Grade: {row[3]}")

    def update_grade(self, student_id, new_grade):
        self.db.execute("UPDATE Students SET Grade = ? WHERE id = ?", (new_grade, student_id))
        print("Student updated successfully!")

    def delete(self, student_id):
        rows = self.db.fetchall("SELECT * FROM Students WHERE id = ?", (student_id,))
        print(rows)
        if not rows:
            print(f"No student found with ID {student_id}!")
        else:
            self.db.execute("DELETE FROM Students WHERE id = ?", (student_id,))
            print("Student deleted successfully!")

    def search_by_name(self, name):
        rows = self.db.fetchall("SELECT * FROM Students WHERE Name LIKE ?", (f'%{name}%',))
        print(f"Search results for name '{name}':")
        if not rows:
            print("    No students found.")
        for row in rows:
            print(f"  ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Grade: {row[3]}")

    def search_by_grade(self, grade):
        rows = self.db.fetchall("SELECT * FROM Students WHERE Grade = ?", (grade,))
        print(f"Search results for grade '{grade}':")
        if not rows:
            print("    No students found.")
        for row in rows:
            print(f"  ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Grade: {row[3]}")


class Menu:
    def __init__(self):
        self.db = Database()
        self.student = Student(self.db)

    def show(self):
        while True:
            print("\n--- Student Management System ---")
            print("1. Add Student")
            print("2. View Students")
            print("3. Update Student Grade")
            print("4. Delete Student")
            print("5. Search by Name")
            print("6. Search by Grade")
            print("7. Exit")

            choice = input("Enter Choice: ")

            if choice == "1":
                name  = input("Enter name: ")
                age   = int(input("Enter age: "))
                grade = input("Enter grade: ")
                self.student.add(name, age, grade)

            elif choice == "2":
                self.student.view_all()

            elif choice == "3":
                student_id = int(input("Enter student ID to update: "))
                new_grade  = input("Enter new grade: ")
                self.student.update_grade(student_id, new_grade)

            elif choice == "4":
                student_id = int(input("Enter student ID to delete: "))
                self.student.delete(student_id)

            elif choice == "5":
                name = input("Enter the name of student: ")
                self.student.search_by_name(name)

            elif choice == "6":
                grade = input("Enter the grade to search: ")
                self.student.search_by_grade(grade)

            elif choice == "7":
                print("Exiting program...")
                self.db.close()
                break

            else:
                print("Invalid choice, try again.")



if __name__ == "__main__":            
    Menu().show()