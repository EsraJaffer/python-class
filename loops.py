
# odd and even numbers
x=0
y=0
days=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]

# while loop
while (x<=10):

  
   x=x+1
   if x%2==0:
     print(x)
  

#for loop

for y in range(0,10):
    print(y)

# loop through a list
for day in days:
    print(day)

    if day=="Fri":
        break
    print("Have a nice day!")
    break
print(day)

# loop through a list with continue
for day in days:
    if day=="Tue":
        continue
    print(day)