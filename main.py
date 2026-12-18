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
    s2 = Student(2,"pyhthon","Ram","ram@gmail.com")
    s3 = Student(1,"Dart","Ram","Ram@gmail.com")
    service.add_student(s1)
    service.add_student(s2)
    service.add_student(s3)


    service.display_students()
    # print(s1.email)
    # s1.email = "new@gmail.com"
    # t1 = Teacher(101,"Python","Ram","ram@gmail.com")
    # display_user([s1,t1])
    # s1.show_role()

main()

