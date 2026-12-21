from abc import ABC, abstractmethod
import json
import os

FILE = "students.json"

class User(ABC):
    def __init__(self,name,email):
        self.name = name
        self._email = email

    def show_info(self):
        print("Name: ",self.name)
        print("Email: ",self._email)

    @abstractmethod

    def show_role(self):
        pass

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self,new_email):
        if "@" in new_email and "." in new_email:
            self._email = new_email
            print("New email is updated")
        else:
            print("Invalid email")

class Student(User):
    def __init__(self,student_id,courses,name,email):
        self.student_id = student_id
        self.courses = courses
        super().__init__(name,email)
        self.grades = {}

    def show_role(self):
        self.show_info()
        print("I am a student")
        print("Student id: ",self.student_id)
        print("Courses:", self.courses)
    
    def enroll_course(self, course):
        if course in self.courses:
            print("Already enrolled in this course")
            return
        self.courses.append(course)
        print("Entrolled successfullu!!")

    def add_grade(self,course,grade):
        if course not in self.courses:
            print("Student is not enrolled in this course")
            return
        self.grades[course] = grade
        print("Grade added")

    def get_average(self):
        if not self.grades:
            return 0
        
        total = sum(self.grades.values())
        count = len(self.grades)
        return total/count

    def get_letter_grade(self):
        avg = self.get_average()
        if(avg >= 90):
            return "A"
        elif (avg >=80 and avg < 90):
            return "B"

        elif (avg >=70 and avg < 80):
            return "C"

        else:
            return "F"

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "email": self._email,
            "courses": self.courses,
            "grades": self.grades
        }

class StudentService:
    def __init__(self):
        self.students = []

    def add_student(self,student):
        for existing_student in self.students:
            if existing_student.student_id == student.student_id:
                print("Student already exists")
                return
        self.students.append(student)
        print("Student registered sucessfully!!")
        print("--------------------")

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
        else:
            self.students.remove(student)
            print("Student remove sucessfully")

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

class Teacher(User):
    def __init__(self,teacher_id,subject,name,email):
        super().__init__(name,email)
        self.teacher_id = teacher_id
        self.subject = subject

    def show_role(self):
        self.show_info()
        print("I am a Teacher")
        print("Teacher ID",self.teacher_id)
        print("Subject:",self.subject)

def display_user(users):
        for user in users:
            user.show_role()

def main():
   service = StudentService()
   service.load_from_file()

   while True:
    print("\n=====Student Management System ======")
    print("1. Register Student")
    print("2. Display all students")
    print("3. Search student by ID")
    print("4. Update student email")
    print("5. Delete student")
    print("6. Enroll Student in course")
    print("7. Add grade")
    print("8. show student result")
    print("e. Exit")

    choice = input("Enter the choice: ").strip().lower()

    if choice == "e":
        service.save_to_file()
        print("Good Bye")
        break

    if choice == "1":
        s_id = int(input("Enter the id of the student: "))
        s_course = input("Enter the course of the student: ")
        s_name =input("Enter the name of the student: ")
        s_email = input("Enter the email of the students: ")
        s = Student(s_id,[s_course],s_name,s_email)
        service.add_student(s)
    
    elif choice == "2":
        service.display_students()

    elif choice == "3":
        s_id = int(input("Enter the id of the student to search: "))
        result = service.search_student(s_id)
        if result is None:
            print("No student found!!")
        else:
            result.show_role()
    
    elif choice == "4":
        s_id = int(input("Enter the student id to update the email of that student: "))
        s_new_email = input("Enter the new E-mail of the student: ")
        service.update_student_email(s_id,s_new_email)
    
    elif choice== "5":
        s_id = int(input("Enter the id of student to delete!: "))
        service.delete_student(s_id)

    elif choice == "6":
        s_id = int(input("Enter the id of the students: "))
        s_course = input("Enter the course of the student: ")
        result = service.search_student(s_id)

        if result is None:
            print("No student found!!")
        else:
            result.enroll_course(s_course)

    elif choice == "7":
        s_id = int(input("Enter the ID of student: "))
        s_course = input("Enter the name of the course: ")
        s_grade = int(input("Enter the grade of that course"))
        result = service.search_student(s_id)

        if result is None:
            print("No student found!!")
        else:
            result.add_grade(s_course,s_grade)
    
    elif choice == "8":
        s_id = int(input("Enter the id of the student: "))
        result = service.search_student(s_id)
        if result is None:
            print("No student found!!")
        else:
            print("Name:",result.name)
            print("Grades:",result.grades)
            print("Average: ",result.get_average())
            print("Marks: ",result.get_letter_grade())


    else:
        print("Invalid choice, try again")

    

main()

