# typecasting - converting one type to another type

# implicit - automatic
# explicit - manual

# implicit

x = 10
y = 10.5
z = x + y
print(z)
print(type(z))

m = True
n = x + m
print(n)

##a = "10" + 60
##print(a)     # error


a = "10" + "60"
print(a) 


# explicit

a1 = "40"
a2 = 25
a3 = int(a1) + a2
print(a3)
print(type(a3))

b1 = True
boolToInt = int(b1)
print(boolToInt)

BoolToStr = str(b1)
print(type(BoolToStr))

# list to tuple
myList = [10,20,40,56]
print(myList)
ListToTuple = tuple(myList)
print(ListToTuple)
print(type(ListToTuple))






