#functions is code that exceucutes
#fuction can be reused
#functions can only work when u call them

def sayHello(name):
    print("Hello world im learning functions")

#passing a parameter
def greeting (name):
    print(f"Hello {name} ")

def getSum(x,y):
    z= x+y
    return z

total=getSum(30,70)

def rollover(a,b):
    k=a-b
    return k

total=rollover(30,70)

def rollover(a,b):
    k=a*b
    return k

total=rollover(30,550)

def rollover(a,b):
    k=a/b
    return k

total=rollover(30,5)

print(total)
sayHello()
greeting("Esra")
print("Jaffer")

