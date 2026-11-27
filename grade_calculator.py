# Assignment 02 FAQ: Display grade based on marks

try:
    marks = float(input("Enter marks (0-100): "))

    if marks < 0 or marks > 100:
        print("Marks must be between 0 and 100.")
    elif marks >= 90:
        grade = "O"
    elif marks >= 80:
        grade = "A+"
    elif marks >= 70:
        grade = "A"
    elif marks >= 60:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    elif marks >= 40:
        grade = "P"
    else:
        grade = "F"

    if 0 <= marks <= 100:
        print("Grade:", grade)
except ValueError:
    print("Please enter a valid number.")
