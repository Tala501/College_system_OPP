import requests
import json
from models.student import Student
from models.lecturer import Lecturer
from database.db_manager import DBManager

class MainController:
    def __init__(self):
        self.db_manager = DBManager()
        self.ai_model = "llama3.1:latest" 

    def create_student(self, id_number, full_name, address, student_id):
        new_student = Student(id_number, full_name, address, student_id)
        success = self.db_manager.add_student(new_student)
        if success:
            return f"Success: Student {full_name} added."
        else:
            return "Error: Could not add student (ID might exist)."

    def create_lecturer(self, id_number, full_name, address, employee_id, salary):
        new_lecturer = Lecturer(id_number, full_name, address, employee_id, salary)
        success = self.db_manager.add_lecturer(new_lecturer)
        if success:
            return f"Success: Lecturer {full_name} added."
        else:
            return "Error: Could not add lecturer."

    def delete_student(self, id_number):
        success = self.db_manager.delete_student(id_number)
        if success:
            return f"Success: Student {id_number} deleted."
        else:
            return f"Error: Student {id_number} not found."

    def get_all_students(self):
        return self.db_manager.get_all_students()

    def get_all_lecturers(self):
        return self.db_manager.get_all_lecturers()

    def ask_ai_assistant(self, question):
        print("Thinking... (Sending data to AI)")
        students = self.get_all_students()
        lecturers = self.get_all_lecturers()
        context_data = f"Current List of Students: {students}\n Current List of Lecturers: {lecturers}"
        prompt = f"""
        You are a helpful assistant for a college management system.
        Here is the current data:
        {context_data}
        User Question: {question}
        Answer based strictly on the data provided above.
        """
        url = "http://localhost:11434/api/generate"
        payload = {"model": self.ai_model, "prompt": prompt, "stream": False}
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                return response.json().get("response", "No response text found.")
            else:
                return f"Error from AI Server: {response.status_code}"
        except Exception as e:
            return f"Connection Error: Is Ollama running? ({str(e)})"