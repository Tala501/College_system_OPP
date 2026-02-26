from models.person import Person

class Lecturer(Person):
    def __init__(self, id_number, full_name, address, employee_id, salary):
        super().__init__(id_number, full_name, address)
        self.employee_id = employee_id
        self.salary = float(salary)

    def __str__(self):
        return super().__str__() + f" | Emp ID: {self.employee_id} | Salary: {self.salary}"