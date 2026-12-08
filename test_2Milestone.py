import unittest
from MileStone import Student, save_students, read_students


class test_Student(unittest.TestCase):
    def setUp(self):
        self.testStudent = Student(1234, "Youssef")

    def test_average(self):
        self.testStudent.add_grade(0)
        self.testStudent.add_grade(25)
        self.testStudent.add_grade(50)
        self.testStudent.add_grade(75)
        self.testStudent.add_grade(100)

        self.assertEqual(self.testStudent.calculate_average(), 50)

    def test_emptyGrade(self):
        self.emptyStudent = Student(123, "Youss")
        self.assertEqual(self.emptyStudent.calculate_average(), 0)

    def test_file(self):
        self.testStudent2 = Student(123, "Joe")
        self.testStudent2.add_grade(10)
        save_students("students.txt", [self.testStudent2])
        self.result = read_students("students.txt")
        self.assertEqual(self.result[0].id, "123")
        self.assertEqual(self.result[0].name, "Joe")
        self.assertEqual(self.result[0].grade, [10.0])

    def test_missingFile(self):
        self.assertEqual(read_students("FileDoesNotExist.txt"), [])


if __name__ == "__main__":
    unittest.main()