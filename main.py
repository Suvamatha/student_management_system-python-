from models import Student
from service import StudentService

def display_user(users):
        for user in users:
            user.show_role()

def get_int(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please enter a valid number")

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
        s_id = get_int("Enter the id of the student: ")
        s_course = input("Enter the course of the student: ")
        s_name =input("Enter the name of the student: ")
        s_email = input("Enter the email of the students: ")
        s = Student(s_id,[s_course],s_name,s_email)
        service.add_student(s)
    
    elif choice == "2":
        service.display_students()

    elif choice == "3":
        s_id = get_int("Enter the id of the student to search: ")
        result = service.search_student(s_id)
        if result is None:
            print("No student found!!")
        else:
            result.show_role()
    
    elif choice == "4":
        s_id = get_int("Enter the student id to update the email of that student: ")
        s_new_email = input("Enter the new E-mail of the student: ")
        service.update_student_email(s_id,s_new_email)
    
    elif choice== "5":
        s_id = get_int("Enter the id of student to delete!: ")
        service.delete_student(s_id)

    elif choice == "6":
        s_id = get_int("Enter the id of the students: ")
        s_course = input("Enter the course of the student: ")
        result = service.search_student(s_id)

        if result is None:
            print("No student found!!")
        else:
            result.enroll_course(s_course)

    elif choice == "7":
        s_id = get_int("Enter the ID of student: ")
        s_course = input("Enter the name of the course: ")
        s_grade = get_int("Enter the grade of that course")
        result = service.search_student(s_id)

        if result is None:
            print("No student found!!")
        else:
            result.add_grade(s_course,s_grade)
    
    elif choice == "8":
        s_id = get_int("Enter the id of the student: ")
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

