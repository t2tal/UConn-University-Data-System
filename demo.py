from university import University

def main():
    """demo of the university system and loads cvs files.
    author: talia solla"""
    uconn = University()
    
    uconn.load_catalog("course_catalog.csv")
    uconn.load_university_data("university_data.csv")

    s1 = uconn.get_student("STU00001")
    if s1:
        for c in s1.get_courses():
            s1.update_grade(c, "A")
    c1 = uconn.get_students_in_course("CSE2050")

    print("-"*45)
    print("      UCONN DEMO")
    print("-"*45)

    # nina's student gpa
    print("\nSTUDENT GPA")
    print(f"    {s1.name}'s GPA: {s1.calculate_gpa()}")

    # talia's students in a course
    print("\nSTUDENTS IN COURSE")
    print(f"    Students in CSE2050:")

    students = []
    for student in c1:
        students.append(student.name)
    print(students)

    # nina's course info for a student
    print("\nCOURSE INFO FOR A STUDENT")
    print(s1.get_course_info())

    # nina's gpa stats
    print("\nUNIVERSITY-WIDE GPA STATS")
    print(f"    Average GPA: {uconn.mean_gpa():.2f}")
    print(f"    Median GPA:  {uconn.median_gpa():.2f}")

    # yagiz's course stats
    print("\nCOURSE-LEVEL STATS: CSE2050")
    cse2050 = uconn.get_course("CSE2050")
    if cse2050:
        stats = cse2050.grade_stats() 
        print(f"    Mean Grade:   {stats['mean']:.2f}")
        print(f"    Median Grade: {stats['median']}")
        print(f"    Mode Grade:   {stats['mode']}")

    # talia's intersection logic
    print("\n[3] INTERSECTION")
    uconn.print_intersection("CSE1010", "MATH1010")

    # talia's deans list
    print("\n[4] DEAN'S LIST: GPA >= 3.7")
    honors = uconn.get_deans_list()
    if honors:
        for name in honors:
            print(f"    * {name}")
    else:
        print("    No one qualified.")

    print("-"*45)
    print("          VUALÁ! END OF DEMO")
    print("-"*45)

if __name__ == "__main__":
    main()
