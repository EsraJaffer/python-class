num=int (input("Enter first number: "))
num2=int (input("Enter second number: "))

operation = input("Enter operation (+, -, *, /): ")
if operation == "+":
    result = num + num2
    print(f"The result of {num} + {num2} is {result}")

elif operation == "-": 
    result = num - num2
    print(f"The result of {num} - {num2} is {result}")

elif operation == "*": 
    result = num * num2
    print(f"The result of {num} * {num2} is {result}")

elif operation == "/":
    result = num / num2
    print(f"The result of {num} / {num2} is {result}")

else:
    print("Invalid operation")

     