import csv
from course import Course
from milestone1 import Student

class University:
    """university class (task 3)
     by Talia Solla"""

    def __init__(self):
        """sets up the empty dictionaries to hold students and courses.
        author: Talia Solla"""
        self.students = {}  
        self.courses = {}   

    def add_course(self, course_code, num_credits):
        """adds a course to the university's course catalog."""
        if course_code in self.courses:
            return self.courses[course_code] 
        
        new_course = Course(course_code, int(num_credits))
        self.courses[course_code] = new_course
        return new_course
    
    def add_student(self, student_id, name):
        """adds a student to the university"""
        if len(student_id) != 8 or not student_id.startswith('STU') or not name:
            return None
        
        if student_id in self.students:
            return self.students[student_id]
            
        new_student = Student(student_id, name)
        self.students[student_id] = new_student
        return new_student
    
    def get_student(self, student_id):
        """looks up a student by their ID and returns the object.
        author: Talia Solla"""
        return self.students.get(student_id)
    
    def get_course(self, course_code):
        """looks up a course by its code and returns the object.
        author: Talia Solla"""
        return self.courses.get(course_code)
    
    def get_course_enrollment(self, course_code):
        """finds out how many students are in a specific course.
        author: Talia Solla"""
        if course_code not in self.courses:
            return None
        
        #uses Yagiz's get_student_count method
        course = self.courses[course_code]
        return course.get_student_count()
    
    def get_students_in_course(self, course_code):
        """returns the actual list of student objects in a course.
        author: Talia Solla"""
        if course_code not in self.courses:
            return None
        
        course = self.courses[course_code]
        return course.students

    def load_catalog(self, filename):
        """reads the course csv file and adds all the courses to the university.
        author: Talia Solla"""
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                self.add_course(row['course_code'], row['credits'])

    def load_university_data(self, filename):
        """reads the student csv file, adds the students, and enrolls them in their classes.
        author: Talia Solla"""
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                student = self.add_student(row['student_id'], row['name'])
                
                if student is not None:
                    courses_str = row['courses']
                    if courses_str:
                        course_entries = courses_str.split(';')
                        for entry in course_entries:
                            if ':' in entry:
                                c_code, grade = entry.split(':')
                                course_obj = self.get_course(c_code)
                                if course_obj:
                                    student.enroll(course_obj, grade)
    def get_deans_list(self):
        """optional extra credit: finds all students with a gpa of 3.7 or higher.
        author: Talia Solla"""
        deans_list = []
        for student in self.students.values():
            #uses nina's calculate_gpa method
            if student.calculate_gpa() >= 3.7:
                deans_list.append(student.name)
        
        return deans_list
    
    def get_common_students(self, course1, course2):
        """finds students in both courses
        author: Talia Solla"""
        list1 = self.get_students_in_course(course1)
        list2 = self.get_students_in_course(course2)

        if not list1 or not list2:
            return []
        
        common = []
        
        for s1 in list1:
            for s2 in list2:
                if s1.student_id == s2.student_id:
                    common.append(s1.name)
        return common
                
    def print_intersection(self, c1, c2):
        """prints the names of students in both courses for demo.
        author: Talia Solla"""

        shared = self.get_common_students(c1, c2)
        print(f"Students in both {c1} and {c2}:")

        if len(shared) == 0:
            print("    No students are in both courses.")
        else:
            for name in shared:
                print(f"    * {name}")

    def mean_gpa(self):
        """Returns the mean of all students’ GPAs
Designed by Nina Wei"""
        if len(self.students) == 0:
            return 0.0
        total_gpa = 0
        for student in self.students.values():
            total_gpa += student.calculate_gpa()
        return total_gpa/len(self.students)

    def median_gpa(self):
        """Returns the median of all students’ GPAs
Designed by Nina Wei"""
        if len(self.students) == 0:
            return 0.0
        total_gpa = []
        for student in self.students.values():
            total_gpa.append(student.calculate_gpa())
        total_gpa.sort()
        median = len(total_gpa)//2
        if len(total_gpa) % 2 == 1:
            return total_gpa[median]
        else:
            return (total_gpa[median - 1] + total_gpa[median])/2