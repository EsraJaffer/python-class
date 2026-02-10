#Practical assessment 3
#Working with Built-in Modules Objective

# Section 1: Using math module for calculations
import math
import os
import datetime
import random
import statistics

print("Section 1: Using Built-in Modules")
num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")

#calculations

addition=num1 + num2
subtraction=num1 - num2
multiplication=num1 * num2
division=num1 / num2
square_root_num1=math.sqrt(num2)


if operation == "+":
    print(f"The result of {num1} + {num2} is {addition}")

elif operation == "-":
    print(f"The result of {num1} - {num2} is {subtraction}")


elif operation == "*":
    print(f"The result of {num1} * {num2} is {multiplication}")


elif operation == "/":
    print(f"The result of {num1} / {num2} is {division}")


elif operation == "sqrt":
    print(f"The square root of {num1} is {square_root_num1}")


else:
    print("Invalid operation")



# Section 2: Using os module
print("\nSection 2: Using os Module")
current_directory = os.getcwd()
print(f"Current Working Directory: {current_directory}")

#listing files and directories
items = os.listdir(current_directory)
for item in items:
 
 print('\n', item)



# Section 3: Using datetime module
print("\nSection 3: Using datetime Module") 
current_datetime = datetime.datetime.now() 
print(f"Current Date and Time: {current_datetime}")
current_date = current_datetime.date()
print(f"Current Date: {current_date}")



 # Section 4: Using random module
print("\nSection 4: Using random Module")

random_number = random.randint(1, 100)
print(f"Random Number between 1 and 100: {random_number}")

colours=['Red', 'Blue', 'Green', 'Yellow', 'Purple']
random_colour = random.choice(colours)
print(f"Random Colour from the list: {random_colour}")
print("\n")



#sectin 5: statistics module
print("Section 5: Using statistics Module")

numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

an= statistics.mean(numbers)
med= statistics.median(numbers)
dev= statistics.stdev(numbers)

print(f"data: {numbers}")
print(f"Mean (Average): {an}")
print(f"Median: {med}")
print(f"Standard Deviation: {dev}")

print("\nEnd of Assessment")