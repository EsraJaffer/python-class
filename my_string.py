greetings = "hello, CodeTribers! "
age = 25
name= "John"

#concatenate  integer to string
age = str(age)

print(greetings + "Today im learning about strings.")

#concatenate string and integer

print("My Name is" + name  + " i am" + age + "years old.")

#different way to concatenate string and integer
print(f"My Name is {name} i am {age} years old.")

print(greetings.capitalize())
print(greetings.upper())


print(greetings.lower())
print(greetings.swapcase())

print(len(greetings))
print(greetings.replace("CodeTribers","World"))