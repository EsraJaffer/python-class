# is a file containing set of functions you want to include in your application
#Core Modules

import datetime
import math

#PIP modules
import camelcase

#Using the datetime module to work with dates and times
today = datetime.date.today()
month = datetime.date.today().month
day = datetime.datetime.now().day
time = datetime.datetime.now().time()
print(today)
print(month)
print(day)
print(time)

#Using the math module to perform mathematical operations
print(math.sqrt(16))
print(math.sqrt(25))
print(math.sqrt(64))
print(math.pi)

#PIP - Python Package Installer
c=camelcase.CamelCase()
text="hello world from esra"
print(c.hump(text))