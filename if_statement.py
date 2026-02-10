


age = int(input("Enter your age: "))

#cast
age=int(age)
if age >=18:
    print("You are eligible to vote.")

else:
    print("You are not eligible to vote.")
    
marks = int(input("Enter your marks: "))
#cast
marks=int(marks)

#grading system 
if marks >=90:
    print("Grade A")

elif marks >=75:
    print("Grade B")

elif marks >=60:
    print("Grade C")

elif marks >=50:
    print("Grade D")

else : 
    print("Failed")