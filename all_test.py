import unittest
from milestone1 import Student
from course import Course
from university import University

#task 1 course tests (yagiz)
import unittest
from course import Course

# Local mapping to keep tests stable even if you move constants around.
GRADE_POINTS = {
    "A": 4.0, "A-": 3.7,
    "B+": 3.3, "B": 3.0, "B-": 2.7,
    "C+": 2.3, "C": 2.0, "C-": 1.7,
    "D": 1.0,
    "F": 0.0
}


class DummyStudent:
    """Minimal Student-like object for Task 1 tests.
    Designed by: Yagiz Sarikayalar """
    def __init__(self, student_id: str, name: str):
        self.student_id = student_id
        self.name = name

    def __repr__(self):
        return f"DummyStudent({self.student_id}, {self.name})"


class DummyStudentWithCourses(DummyStudent):
    """
    Designed by: Yagiz Sarikayalar 
    """
    def __init__(self, student_id: str, name: str):
        super().__init__(student_id, name)
        self.courses = {}


class TestCourseTask1(unittest.TestCase):
    """
    Designed by: Yagiz Sarikayalar 
    """
    def test_course_creation(self):
        course = Course("CSE2050", 3)
        self.assertEqual(course.course_code, "CSE2050")
        self.assertEqual(course.credits, 3)
        self.assertEqual(course.get_student_count(), 0)
        self.assertEqual(course.students, [])

    def test_course_creation_invalid_code(self):
        with self.assertRaises(ValueError):
            Course("", 3)
        with self.assertRaises(ValueError):
            Course("   ", 3)
        with self.assertRaises(ValueError):
            Course(123, 3)  # type: ignore

    def test_course_creation_invalid_credits(self):
        with self.assertRaises(ValueError):
            Course("CSE2050", 0)
        with self.assertRaises(ValueError):
            Course("CSE2050", -1)
        with self.assertRaises(ValueError):
            Course("CSE2050", "3")  # type: ignore

    def test_add_student(self):
        course = Course("CSE2050", 3)
        s1 = DummyStudent("STU00001", "Alice")
        course.add_student(s1)
        self.assertEqual(course.get_student_count(), 1)
        self.assertIs(course.students[0], s1)

    def test_prevent_duplicate_same_object(self):
        course = Course("CSE2050", 3)
        s1 = DummyStudent("STU00001", "Alice")
        course.add_student(s1)
        course.add_student(s1)
        self.assertEqual(course.get_student_count(), 1)

    def test_prevent_duplicate_same_student_id_different_objects(self):
        course = Course("CSE2050", 3)
        s1a = DummyStudent("STU00001", "Alice")
        s1b = DummyStudent("STU00001", "Alice Clone")
        course.add_student(s1a)
        course.add_student(s1b)
        self.assertEqual(course.get_student_count(), 1)

    def test_add_student_none_rejected(self):
        course = Course("CSE2050", 3)
        with self.assertRaises(ValueError):
            course.add_student(None)


class TestCourseStats(unittest.TestCase):
    """
    Designed by: Yagiz Sarikayalar 
    """
    def test_stats_no_students(self):
        course = Course("CSE2050", 3)
        self.assertIsNone(course.mean_grade_points())
        self.assertIsNone(course.median_grade_points())
        self.assertIsNone(course.mode_grade_points())

    def test_stats_students_but_no_grades_for_this_course(self):
        course = Course("CSE2050", 3)
        s1 = DummyStudentWithCourses("STU00001", "Alice")
        course.add_student(s1)  # student enrolled but missing grade entry in s1.courses
        self.assertIsNone(course.mean_grade_points())
        self.assertIsNone(course.median_grade_points())
        self.assertIsNone(course.mode_grade_points())

    def test_mean_median_mode_basic(self):
        
        course = Course("CSE2050", 3)

        s1 = DummyStudentWithCourses("STU00001", "Alice")
        s2 = DummyStudentWithCourses("STU00002", "Bob")
        s3 = DummyStudentWithCourses("STU00003", "Cara")

        s1.courses[course] = "A"     # 4.0
        s2.courses[course] = "B"     # 3.0
        s3.courses[course] = "B"     # 3.0

        course.add_student(s1)
        course.add_student(s2)
        course.add_student(s3)

        expected_mean = (GRADE_POINTS["A"] + GRADE_POINTS["B"] + GRADE_POINTS["B"]) / 3
        self.assertAlmostEqual(course.mean_grade_points(), expected_mean)
        self.assertEqual(course.median_grade_points(), 3.0)
        self.assertEqual(course.mode_grade_points(), [3.0])

    def test_median_even_count(self):
        course = Course("CSE2050", 3)

        s1 = DummyStudentWithCourses("STU00001", "Alice")
        s2 = DummyStudentWithCourses("STU00002", "Bob")

        s1.courses[course] = "A-"    # 3.7
        s2.courses[course] = "C"     # 2.0

        course.add_student(s1)
        course.add_student(s2)

        expected_median = (GRADE_POINTS["A-"] + GRADE_POINTS["C"]) / 2
        self.assertEqual(course.median_grade_points(), expected_median)

    def test_mode_multiple_modes(self):
        course = Course("CSE2050", 3)

        s1 = DummyStudentWithCourses("STU00001", "A")
        s2 = DummyStudentWithCourses("STU00002", "B")
        s3 = DummyStudentWithCourses("STU00003", "C")
        s4 = DummyStudentWithCourses("STU00004", "D")

        s1.courses[course] = "A"   # 4.0
        s2.courses[course] = "A"   # 4.0
        s3.courses[course] = "B"   # 3.0
        s4.courses[course] = "B"   # 3.0

        course.add_student(s1)
        course.add_student(s2)
        course.add_student(s3)
        course.add_student(s4)

        # Two modes: 4.0 and 3.0
        self.assertEqual(course.mode_grade_points(), [3.0, 4.0])


if __name__ == "__main__":
    unittest.main()

#task 2 student test (nina)
class TestStudent(unittest.TestCase):
    """Tests Student class
    Designed by Nina Wei"""
    def test_creation(self):
        """Tests creation of a student object
        Designed by Nina Wei"""
        s1 = Student("STU12345", "Bob")
        self.assertEqual(s1.student_id, "STU12345")
        self.assertEqual(s1.name, "Bob")
        self.assertEqual(s1.courses, {})

    def test_invalid_id(self):
        """Tests that an invalid student ID will raise ValueError
        Designed by Nina Wei"""
        with self.assertRaises(ValueError):
            Student("12345STU", "Bob")

    def test_empty_name(self):
        """Tests that an empty name will raise ValueError
        Designed by Nina Wei"""
        with self.assertRaises(ValueError):
            Student("STU12345", "")

    def test_enroll(self):
        """Tests enroll function
        Designed by Nina Wei"""
        s1 = Student("STU12345", "Bob")
        c1 = Course("CSE2050", 3)
        s1.enroll(c1, "A")
        self.assertIn(c1, s1.courses)
        self.assertIn(s1, c1.students)

    def test_duplicate(self):
        """Tests that a duplicate course when enrolling raises ValueError
        Designed by Nina Wei"""
        s1 = Student("STU12345", "Bob")
        c1 = Course("CSE2050", 3)
        s1.enroll(c1, "A")
        with self.assertRaises(ValueError):
            s1.enroll(c1, "B")

    def test_invalid_grade(self):
        """Tests that an invalid grade returns ValueError
        Designed by Nina Wei"""
        s1 = Student("STU12345", "Bob")
        c1 = Course("CSE2050", 3)
        with self.assertRaises(ValueError):
            s1.enroll(c1, "a")

    def test_gpa_1course(self):
        """Tests GPA calculation for one course
        Designed by Nina Wei"""
        s1 = Student("STU12345", "Bob")
        c1 = Course("CSE2050", 3)
        s1.enroll(c1, "A")
        self.assertEqual(s1.calculate_gpa(), 4.0)

    def test_gpa_3course(self):
        """Tests GPA calculation for three courses
        Designed by Nina Wei"""
        s1 = Student("STU12345", "Bob")
        c1 = Course("CSE2050", 3)
        c2 = Course("MATH1010", 3)
        c3 = Course("PHYS1401", 4)
        s1.enroll(c1, "A")
        s1.enroll(c2, "B")
        s1.enroll(c3, "C")
        self.assertEqual(s1.calculate_gpa(), 2.9)

    def test_gpa_0course(self):
        """Tests GPA calculations for zero courses
        Designed by Nina Wei"""
        s1 = Student("STU12345", "Bob")
        self.assertEqual(s1.calculate_gpa(), 0.0)

    def test_get_courses(self):
        """Tests get_courses function
        Designed by Nina Wei"""
        s1 = Student("STU12345", "Bob")
        c1 = Course("CSE2050", 3)
        s1.enroll(c1, "A")
        self.assertEqual(len(s1.get_courses()), 1)
        self.assertIn(c1, s1.get_courses())

    def test_get_course_info(self):
        """Tests get_course_info function
        Designed by Nina Wei"""
        s1 = Student("STU12345", "Bob")
        c1 = Course("CSE2050", 3)
        s1.enroll(c1, "A")
        info = s1.get_course_info()
        self.assertEqual(info[0]["course_code"], "CSE2050")
        self.assertEqual(info[0]["grade"], "A")
        self.assertEqual(info[0]["credits"], 3)

    def test_get_course_info2(self):
        """Tests get_course_info function for second course
        Designed by Nina Wei"""
        s1 = Student("STU12345", "Bob")
        c1 = Course("CSE2050", 3)
        c2 = Course("MATH1010", 3)
        s1.enroll(c1, "A")
        s1.enroll(c2, "B")
        info = s1.get_course_info()
        self.assertEqual(info[1]["course_code"], "MATH1010")
        self.assertEqual(info[1]["grade"], "B")
        self.assertEqual(info[1]["credits"], 3)

   
#task 3 university test (talia)
class TestUniversity(unittest.TestCase):
    """tests for the university class.
        Designed by: Talia Solla
    """

    def test_university_creation(self):
        """test object creation author: Talia Solla"""
        uconn = University()
        self.assertIsInstance(uconn, University)
        self.assertEqual(uconn.students, {})
        self.assertEqual(uconn.courses, {})

    def test_add_course(self):
        """test adding a course author: Talia Solla"""
        uconn = University()
        c1 = uconn.add_course("CSE2050", 3)
        self.assertIsInstance(c1, Course)
        self.assertEqual(c1.course_code, "CSE2050")
        self.assertIn("CSE2050", uconn.courses)

    def test_duplicate_course(self):
        """test duplicate course objects author: Talia Solla"""
        uconn = University()
        uconn.add_course("CSE2050", 3)
        c2 = uconn.add_course("CSE2050", 3) 
        self.assertIsNone(c2) 

    def test_add_student(self):
        """test adding a student author: Talia Solla"""
        uconn = University()
        s1 = uconn.add_student("STU00001", "Talia Solla")
        self.assertIsInstance(s1, Student)
        self.assertEqual(s1.student_id, "STU00001")
        self.assertIn("STU00001", uconn.students)

    def test_duplicate_student(self):
        """test adding duplicate student author: Talia Solla"""
        uconn = University()
        uconn.add_student("STU00001", "Talia Solla")
        s2 = uconn.add_student("STU00001", "Jane Doe") 
        self.assertIsNone(s2)

    def test_get_student_info(self):
        """test getting student info author: Talia Solla"""
        uconn = University()
        s1 = uconn.add_student("STU00001", "Talia Solla")
        found = uconn.get_student("STU00001")
        self.assertEqual(found, s1)

    def test_get_nonexistent_student(self):
        """test getting non-existent student info author: Talia Solla"""
        uconn = University()
        missing = uconn.get_student("STU99999")
        self.assertIsNone(missing)

    def test_get_course(self):
        """test getting course author: Talia Solla"""
        uconn = University()
        c1 = uconn.add_course("CSE2050", 3)
        found = uconn.get_course("CSE2050")
        self.assertEqual(found, c1)

    def test_get_nonexistent_course(self):
        """test getting non-existent course author: Talia Solla"""
        uconn = University()
        missing = uconn.get_course("CSE9999")
        self.assertIsNone(missing)

    def test_deans_list_logic(self):
        uni = University()
        c1 = uni.add_course("CSE2050", 3)

        s1 = uni.add_student("STU99999", "Smartie")
        s1.enroll(c1, "A")
        
        s2 = uni.add_student("STU11111", "Slacker")
        s2.enroll(c1, "C")
        
        deans_list = uni.get_deans_list()
        
        self.assertIn("Smartie", deans_list)  
        self.assertNotIn("Slacker", deans_list) 
    
    #test mean and median gpa made by nina, but added to university test class by talia since it uses the class functions
    def test_mean_median_odd(self):
        """Tests the mean and median GPA functions when there are an odd number of students 
Designed by Nina Wei"""
        uni = University()
        c1 = uni.add_course("CSE2050", 3)
        c2 = uni.add_course("MATH1010", 3)
        c3 = uni.add_course("PHYS1401", 4)
        s1 = uni.add_student("STU12345", "Bob")
        s2 = uni.add_student("STU67890", "Alice")
        s3 = uni.add_student("STU00000", "Claire")
        s1.enroll(c1, "C")
        s2.enroll(c2, "B")
        s3.enroll(c3, "C")
        self.assertAlmostEqual(uni.mean_gpa(), 2.33, places=2)
        self.assertAlmostEqual(uni.median_gpa(), 2.0, places=2)

    def test_mean_median_even(self):
        """Tests the mean and median GPA functions when there are an even number of students 
Designed by Nina Wei"""
        uni = University()
        c1 = uni.add_course("CSE2050", 3)
        c2 = uni.add_course("MATH1010", 3)
        s1 = uni.add_student("STU12345", "Bob")
        s2 = uni.add_student("STU67890", "Alice")
        s1.enroll(c1, "C")
        s2.enroll(c2, "B")
        self.assertAlmostEqual(uni.mean_gpa(), 2.5, places=2)
        self.assertAlmostEqual(uni.median_gpa(), 2.5, places=2)



if __name__ == "__main__":
    unittest.main()