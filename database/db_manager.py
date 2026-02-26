import sqlite3

class DBManager:
    def __init__(self, db_name="college_system.db"):
        self.db_name = db_name
        self.create_tables()

    def connect(self):
        return sqlite3.connect(self.db_name)

    def create_tables(self):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id_number TEXT PRIMARY KEY,
                full_name TEXT NOT NULL,
                address TEXT,
                student_id TEXT NOT NULL,
                grades TEXT
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS lecturers (
                id_number TEXT PRIMARY KEY,
                full_name TEXT NOT NULL,
                address TEXT,
                employee_id TEXT NOT NULL,
                salary REAL
            )
        ''')

        conn.commit()
        conn.close()

    def add_student(self, student):
        try:
            conn = self.connect()
            cursor = conn.cursor()
            grades_str = str(student.grades)
            cursor.execute('''
                INSERT INTO students (id_number, full_name, address, student_id, grades)
                VALUES (?, ?, ?, ?, ?)
            ''', (student.id_number, student.full_name, student.address, student.student_id, grades_str))
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()

    def add_lecturer(self, lecturer):
        try:
            conn = self.connect()
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO lecturers (id_number, full_name, address, employee_id, salary)
                VALUES (?, ?, ?, ?, ?)
            ''', (lecturer.id_number, lecturer.full_name, lecturer.address, lecturer.employee_id, lecturer.salary))
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()

    def delete_student(self, id_number):
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM students WHERE id_number = ?", (id_number,))
        
        deleted_count = cursor.rowcount
        
        conn.commit()
        conn.close()
        return deleted_count > 0

    def get_all_students(self):
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()
        conn.close()
        return rows

    def get_all_lecturers(self):
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM lecturers")
        rows = cursor.fetchall()
        conn.close()
        return rows