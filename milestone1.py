GRADE_POINTS = {
    'A': 4.0, 'A-': 3.7,
    'B+': 3.3, 'B': 3.0, 'B-': 2.7,
    'C+': 2.3, 'C': 2.0, 'C-': 1.7,
    'D': 1.0,
    'F': 0.0
}

class Student:
    """Student Class (Task 2)
    Designed by Nina Wei"""
    def __init__(self, student_id, name):
        """initializes attributes
        Designed by Nina Wei"""
        student_id = student_id.strip()
        name = name.strip()
        if len(student_id) != 8 or not student_id.startswith("STU"):
            raise ValueError("Invalid student ID")
        if len(name) == 0:
            raise ValueError("Name cannot be empty")
        self.student_id = student_id
        self.name = name
        self.courses = dict()

    def enroll(self, course, grade):
        """Enrolls a student in a course with a given grade & updates the course roster
        Designed by Nina Wei"""
        if course in self.courses:
            raise ValueError("This student is already taking the course")
        if grade not in GRADE_POINTS:
            raise ValueError("Invalid letter grade")
        self.courses[course] = grade
        course.add_student(self)

    def update_grade(self, course, grade):
        """Updates the grade of a student for a given course
        Designed by Nina Wei"""
        if course not in self.courses:
            raise ValueError("Student is not taking this course")
        if grade not in GRADE_POINTS:
            raise ValueError("Invalid letter grade")
        self.courses[course] = grade
    
    def calculate_gpa(self):
        """Calculates and returns the GPA of a student
        Designed by Nina Wei"""
        total_credits = 0
        total_points = 0
        
        for course, grade in self.courses.items():
            credits = course.credits
            total_points += GRADE_POINTS[grade]*credits
            total_credits += credits 
        
        if total_credits == 0:
            return 0.0
        
        return total_points/total_credits
        

    def get_courses(self):
        """Returns a list of courses taken by the student
        Designed by Nina Wei"""
        L = []
        for key in self.courses:
            L.append(key)
        return L
    
    def get_course_info(self):
        """Returns a summary of all enrollments by student
        Designed by Nina Wei"""
        L = []
        for course, grade in self.courses.items():
            L.append({'course_code': course.course_code, 
                      'grade': grade, 
                      'credits': course.credits,})
        return L