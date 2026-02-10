def calculation_grade(grade):
   
     
    if grade >= 90:
        return 'A'
    elif grade >= 80:
        return 'B'
    elif grade >= 70:
        return 'C'
    elif grade >= 60:
        return 'D'
    else:
        return 'F'
    
def student_info(name, grade):
    student_grade = calculation_grade(grade)
    return f'Student Name: {name}, Grade: {student_grade}'

# Example usage
name="John Doe"
grade=85
info = student_info(name, grade)
print(info)

name="Jane Smith"
grade=72
info = student_info(name, grade)
print(info)

name="Emily Davis"
print(student_info(name, grade))
grade=58
info = student_info(name, grade)

name="Michael Brown"
grade= 30
info = student_info(name, grade)

name="Sarah Wilson"
grade=95
info = student_info(name, grade)

print(info)

students = {}  # Dictionary to store student data

while True:
    print("\n--- Enter Student Information ---")
    name = input("Enter student's name: ")

    # Get 3 subject marks
    marks = []
    for i in range(1, 4):
        mark = float(input(f"Enter mark for subject {i}: "))
        marks.append(mark)

    # Calculate average and grade
    average = sum(marks) / len(marks)
    grade = calculation_grade(average)

    # Store in dictionary
    students[name] = {
        "Marks": marks,
        "Average": average,
        "Grade": grade
    }

    print(f"\n{name}'s average: {average:.2f}")
    print(f"{name}'s grade: {grade}")
