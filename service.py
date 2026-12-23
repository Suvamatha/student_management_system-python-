import json
import os

from models import Student

FILE = "students.json"


class StudentService:
    def __init__(self):
        self.students = []

    def add_student(self,student):
        for existing_student in self.students:
            if existing_student.student_id == student.student_id:
                print("Student already exists")
                return False
        self.students.append(student)
        print("Student registered sucessfully!!")
        print("--------------------")
        return True

    def search_student(self, student_id):
        for existing_student in self.students:
            if(existing_student.student_id == student_id):
                return existing_student
        return None
    
    def update_student_email(self,student_id,new_email):
        student = self.search_student(student_id)
        if student is None:
            print("Student not found!!")
        else:
            student.email = new_email

    def delete_student(self,student_id):
        student = self.search_student(student_id)
        if student is None:
            print("Nothing to delete!!")
            return False
        else:
            self.students.remove(student)
            print("Student remove sucessfully")
            return True
    def update_student(self, student_id, name, email, courses):
        student = self.search_student(student_id)
        if student is None:
            return False

        student.name = name
        student.email = email
        student.courses = courses

        for course in list(student.grades):
            if course not in courses:
                del student.grades[course]

        return True

    def  display_students(self):
        for student in self.students:
            student.show_role()
            print("---------------------")
        
    def save_to_file(self):
        data = []
        for student in self.students:
            data.append(student.to_dict())

        with open(FILE,"w") as file:
            json.dump(data,file, indent=4)

        print("Data Saved!!")

    def load_from_file(self):
        if not os.path.exists(FILE):
            return

        with open(FILE, "r") as file:
            data = json.load(file)

        for item in data:
            student = Student(item["student_id"], item["courses"], item["name"], item["email"])
            student.grades = item["grades"]
            self.students.append(student)

