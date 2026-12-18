from abc import ABC, abstractmethod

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

    def show_role(self):
        self.show_info()
        print("I am a student")
        print("Student id: ",self.student_id)
        print("Courses:", self.courses)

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
                print("Student found!!",student_id)
                return existing_student
        return None
    
    def update_student_email(self,student_id,new_email):
        student = self.search_student(student_id)
        if student is None:
            print("Student not found!!")
        else:
            student.email = new_email

    def  display_students(self):
        for student in self.students:
            student.show_role()
            print("---------------------")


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
    s1 = Student(1,"Flutter","Suvam","abc@gmail.com")
    s2 = Student(2,"python","Ram","ram@gmail.com")
    s3 = Student(1,"Dart","Ram","Ram@gmail.com")
    
    service.add_student(s1)
    service.add_student(s2)
    service.add_student(s3)

    service.update_student_email(2, "newram@gmail.com")
    service.update_student_email(99, "x@gmail.com")
    service.update_student_email(1, "wrongemail")
    service.display_students()

    search_id = int(input("Enter the id of the student: "))
    result = service.search_student(search_id)

    if result is None:
        print("No student found!")

    else:
        print("Student found!")
        result.show_role()

main()

