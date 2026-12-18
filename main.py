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
    s1 = Student(1,["Flutter"],"Suvam","abc@gmail.com")
    s2 = Student(2,["python"],"Ram","ram@gmail.com")
    s3 = Student(1,["Dart"],"Ram","Ram@gmail.com")
    s2.add_grade("python",85)
    s2.add_grade("Flutter",90)
    print(s2.grades)
    print("Average:",s2.get_average())
    print("Letter grade:", s2.get_letter_grade())
    # s2.enroll_course("Flutter")
    # s2.enroll_course("Flutter")


    
    # service.add_student(s1)
    # service.add_student(s2)
    # service.add_student(s3)

    # service.delete_student(1)
    # service.delete_student(1)

    # service.update_student_email(2, "newram@gmail.com")
    # service.update_student_email(99, "x@gmail.com")
    # service.update_student_email(1, "wrongemail")
    # service.display_students()

    # search_id = int(input("Enter the id of the student: "))
    # result = service.search_student(search_id)

    # if result is None:
    #     print("No student found!")

    # else:
    #     print("Student found!")
    #     result.show_role()

main()

