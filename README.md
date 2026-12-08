# Student Management System

## System Description
A terminal-based Python application for managing undergraduate and graduate student records, recording grades, computing average and letter grades, sorting student records by average grade, saving and retrieving student data to and from a local text file.

This is designed to run in a Linux shell on a Raspberry Pi.

The application provides a command menu that lets users add student records, enter multiple grades per student, save records to students.txt, and read stored records.

## Classes and Their Methods
- Student(id, name)
  - init(self, id, name): Initializes a student id, student name, and an empty grades list.
  - add_grade(self, grade): Appends a grade if it is within a valid range.
  - show_grade(self): Returns the list of grades.
  - calculate_average(self): Returns the average grade within the list, returns 0 if empty.
  - calculate_grade(self): Calculates letter grade, A >= 90, B >= 80, C >= 70, F < 70.
  - show_info(self): Returns string with ID, name, average, and letter grade.
- graduate(Student)
  - Inherits Student with a student program variable and overrides show_info() to include the program.
- undergraduate(Student)
  - Inherits Student with a student major variable and overrides show_info() to include the major.

## Functions
- Grades_sort(students): Sorts a list of Student or subclasses through their average grade in ascending order, using a bubble sort.
- save_students(filename, students): Opens filename to write, formats each record, and handles IOError.
- read_students(filename): Opens filename for reading, returns the list of objects, and handles FileNotFoundError.
- main: Handle choices 1 (Add Undergraduate), 2 (Add Graduate), 3 (Save Students), 4 (Read Students), and 5 (Exit).

## Usage
Follow instructions from the Menu Command, access the functions and classes through the options given. The file is designed to be easily usable within the main function that automatically runs the software.

## Deployment
Upload the m9.py file onto a Linux shell on the Raspberry Pi:
Create a directory within Linux.
Create a file within the directory.
Paste m9.py into the file.
Use the command python3 m9.py to run the program onto the terminal.

## Testing
This repository has a Testing File that runs different test cases. If any changes are made, test them with the included test file.
- Average grade: Tests if the Class can return the valid average grade.
- Valid grade: Tests if the Class will append an invalid grade to the grades list.
- Empty grade: Tests if the Class can handle an empty grades list.
- Filing: Tests if the Class is able to be saved and read from a file.
- Empty File: Tests if the Class can handle a non-existent file.
