class Person:
    def __init__(self, id_number, full_name, address):
        self.id_number = id_number
        self.full_name = full_name
        self.address = address

    def update_address(self, new_address):
        self.address = new_address

    def __str__(self):
        return f"[ID: {self.id_number}] Name: {self.full_name}, Address: {self.address}"

    def __repr__(self):
        return f"Person({self.id_number}, {self.full_name})"