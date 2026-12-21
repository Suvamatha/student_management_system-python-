import unittest
from models import Student

class TestStudent(unittest.TestCase):

    def test_average(self):
        student = Student(1, ["Python", "Flutter"], "Suvam", "abc@gmail.com")
        student.add_grade("Python", 80)
        student.add_grade("Flutter", 90)
        self.assertEqual(student.get_average(), 85)

    def test_average_with_no_grades(self):
        # your code here
        pass

if __name__ == "__main__":
    unittest.main()