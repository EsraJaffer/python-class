#PEDMAS CALCULATOR
print("Welcome to the PEDMAS Calculator!")
expression = input("Enter a mathematical expression (use +, -, *, /, (), etc.): ")
try:
    result = eval(expression)
    print(f"The result of the expression '{expression}' is: {result}")

except:
    print("Invalid expression. Please try again.")