from models.person import Person

class Student(Person):
    def __init__(self, id_number, full_name, address, student_id):
        super().__init__(id_number, full_name, address)
        self.student_id = student_id
        self.grades = {}

    def add_grade(self, course_name, grade):
        if 0 <= grade <= 100:
            self.grades[course_name] = grade

    def get_average(self):
        if not self.grades:
            return 0
        return sum(self.grades.values()) / len(self.grades)

    def __str__(self):
        return super().__str__() + f" | Student ID: {self.student_id}"