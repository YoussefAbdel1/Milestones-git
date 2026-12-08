class Student: 
    def __init__(self, id, name): 
        self.id = id 
        self.name = name 
        self.grade = []

    def add_grade(self, grade): 
        self.grade.append(grade)

    def show_grade(self): 
        return self.grade

    def calculate_average(self): 
        if(len(self.grade) == 0): 
            return 0
        return sum(self.grade) / len(self.grade)
    
    def calculate_grade(self): 
        average = self.calculate_average() 
        if average >= 90: 
            return 'A'
        elif average >= 80:
            return 'B'
        elif average >= 70:
            return 'C'
        else: 
            return 'F'

    def show_info(self): 
        return f"ID: {self.id}, Name: {self.name}, Average Grade: {self.calculate_average():.2f}, Letter Grade: {self.calculate_grade()}"

class graduate(Student): 
    def __init__(self, id, name, program): 
        super().__init__(id, name)
        self.program = program 

    def show_info(self): 
        return f"ID: {self.id}, Name: {self.name}, Program: {self.program}, Average Grade: {self.calculate_average():.2f}, Letter Grade: {self.calculate_grade()}"

class undergraduate(Student): 
    def __init__(self, id, name, major): 
        super().__init__(id, name)
        self.major = major 

    def show_info(self): 
        return f"ID: {self.id}, Name: {self.name}, Major: {self.major}, Average Grade: {self.calculate_average():.2f}, Letter Grade: {self.calculate_grade()}"



def Grades_sort(students):
    """Sorts students ascendingly by average grade."""
    n = len(students)
    for i in range(n):
        for j in range(0, n - i - 1):
            if students[j].calculate_average() > students[j + 1].calculate_average():
                students[j], students[j + 1] = students[j + 1], students[j]
    return students




def save_students(filename, students):

    try:
        with open(filename, "w") as file:
            print("--- Saved Student Information ---")
            for s in students:
                grades_str = "|".join(str(g) for g in s.grade)
                if isinstance(s, graduate):
                    line = f"graduate,{s.id},{s.name},{s.program},{grades_str}"
                elif isinstance(s, undergraduate):
                    line = f"undergraduate,{s.id},{s.name},{s.major},{grades_str}"
                else:
                    line = f"student,{s.id},{s.name},{grades_str}"

                print(line)
                file.write(line + "\n")
        print(f"Successfully saved to {filename}.")
    except IOError:
        print("Error writing to file.")


def read_students(filename):
   
    students = []
    try:
        with open(filename, "r") as file:
            print("--- File Contents ---")
            for line in file:
                line = line.strip()
                if not line:
                    continue
                print(line)
                parts = line.split(",")
                student_type = parts[0].strip()

                if student_type == "graduate":
                    student_id = parts[1].strip()
                    name = parts[2].strip()
                    program = parts[3].strip()
                    grades_raw = parts[4].strip() if len(parts) > 4 else ""
                    obj = graduate(student_id, name, program)
                elif student_type == "undergraduate":
                    student_id = parts[1].strip()
                    name = parts[2].strip()
                    major = parts[3].strip()
                    grades_raw = parts[4].strip() if len(parts) > 4 else ""
                    obj = undergraduate(student_id, name, major)
                else:
                    student_id = parts[1].strip()
                    name = parts[2].strip()
                    grades_raw = parts[3].strip() if len(parts) > 3 else ""
                    obj = Student(student_id, name)

                if grades_raw:
                    for g in grades_raw.split("|"):
                        obj.add_grade(float(g))

                students.append(obj)
        return students
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist yet.")
        return []

if __name__ == "__main__": 
    exit = False 
    studentList = []
    while( not exit): 
        print("-----Student Management-----")
        print(" 1. Add Undergraduate \n 2. Add Graduate \n 3. Save Students \n 4. Read Students \n 5. Exit")
        choice = input("Enter your choice")
        

        match choice: 
            case "1": 
                id = input("Enter Student id")
                name = input("Enter Student name")
                major = input("Enter Student major")
                student = undergraduate(id,name, major )
                print(f"Student {name} added")

                print("Add Grades: \n 1.Yes \n 2. No")
                add = input("Enter your choice")
                while(add == "1"): 
                    grades = int(input("Enter grade "))
                    student.add_grade(grades)
                    print("Add Grades: \n 1.Yes \n 2. No")
                    add = input("Enter your choice")

                studentList.append(student)

            case "2": 
                id = input("Enter Student id ")
                name = input("Enter Student name ")
                program = input("Enter Student program ")
                student = graduate(id,name, program )
                print(f"Student {name} added")

                print("Add Grades: \n 1.Yes \n 2. No")
                add = input("Enter your choice ")
                while(add == "1"): 
                    grades = int(input("Enter grade "))
                    student.add_grade(grades)
                    print("Add Grades: \n 1.Yes \n 2. No")
                    add = input("Enter your choice ")
                
                studentList.append(student)

            case "3": 
                save_students("students.txt", studentList)
                print("Students succesfully saved ")

            case "4": 
                content = read_students("students.txt")
                for s in content: 
                    s.show_info()

            case "5": 
                exit = True
                print("Exiting program")

            case _: 
                "Enter a valid choice"

        
