# ------------------------------------------------------------------------------------- #
#   File:		Student_Academic_Level.py                                               #
#   Author:	    Arturo Menchaca                                                         #
#   Date: 	    01/20/2026                                                              #
# ------------------------------------------------------------------------------------- #
#   Description:	Program establishes student's Dean's List or Honor Roll status      #
#                                                                                       #
#                   GPA guidelines                                                      #
#                   Honor Roll: 3.25 or above                                           #
#                   Dean's List: 3.5 or above                                           #
# ------------------------------------------------------------------------------------- #
#   Variables:      honors_gpa, deans_gpa (global static integer)                       #
#                   q (loop condition variable)                                         #
#                   student_gpa (integer input value)                                   #
#                   student_lname, student_fname (string input value)                   #
# ------------------------------------------------------------------------------------- #

# Declaring global GPA and program exit variables
honors_gpa = 3.25
deans_gpa = 3.5
q = "ZZZ"

# Welcome prompt for first input
print("\nWelcome! Let's determine whether your student made the Honor Roll and/or Dean's List.\n")
student_lname = input("Please enter the student's last name ('ZZZ' to quit): ")

while (student_lname != q):
    student_fname = input("Please enter the student's first name: ")
    student_gpa = float(input("Please enter the student's GPA: "))
    print()

    # Comparing input values against GPA guidelines
    if student_gpa >= deans_gpa:
        print(f"{student_fname} {student_lname} made the Dean's List")
    if student_gpa >= honors_gpa:
        print(f"{student_fname} {student_lname} made the Honor Roll")
    else:
        print(f"{student_fname} {student_lname} did not make the Dean's List or Honor Roll")
    
    # Next student prompt
    student_lname = input("\nPlease enter the student's last name ('ZZZ' to quit): ")

print("\nExiting program...\n")