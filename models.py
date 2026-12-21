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