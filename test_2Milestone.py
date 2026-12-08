import unittest 
from MileStone import Student 

class test_Student(unittest.TestCase): 
    def setUp(self): 
        self.testStudent = Student(1234,"Youssef",[])

    def test_average(self): 
        self.testStudent.add_grade(0)
        self.testStudent.add_grade(25)
        self.testStudent.add_grade(50)
        self.testStudent.add_grade(75)
        self.testStudent.add_grade(100)

        self.assertEqual(self.testStudent.calculate_average(), 50)

    def test_validGrade(self): 
        self.assertEqual(self.testStudent.add_grade(101), "Enter valid grade")
        self.assertEqual(self.testStudent.add_grade(-1), "Enter valid grade")
        self.assertIsNone(self.testStudent.add_grade(50))

    def test_emptyGrade(self): 
        self.emptyStudent = Student(123, "Youss",[])
        self.assertEqual(self.emptyStudent.calculate_average(), "Not enough grades")

    def test_file(self): 
        self.testStudent2= Student(123,"Joe",10)
        self.testStudent2.save_json("Student.json")
        self.result = self.testStudent2.load_json("Student.json")
        self.assertEqual(self.result.id, 123)
        self.assertEqual(self.result.name, "Joe")
        self.assertEqual(self.result.grade, [10])

    def test_missingFile(self): 
        self.assertEqual(self.testStudent.load_json("FileDoesNotExist.json"), "file not found")

if __name__ == "__main__": 
    unittest.main()
