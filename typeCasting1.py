# type casting - converting one type to another type

# implicit - automatic
# explicit - manually


##n1 = int(input("Enter n1 value : "))
##n2 = int(input( "Enter n2 value: "))
##print(n1 + n2)


# implicit
a = 10
b = 10.5
c = a + b
print(c)
print(type(c))

x = True
z = a + x
print(z)

print( False + True)


# explicit
# str to int
amount = "1000"
strToInt = int(amount)
print(type(strToInt))

# int to bool
rank = 1
intToBool = bool(rank)
print(intToBool)

myList = [1,2,43]
listToTuple = tuple(myList)
print(listToTuple)


# conditional statements

age = int(input("Enter age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("not eligible to vote")


number = int(input("Enter a number: "))
if number > 0:
    print("+ve")
elif number < 0:
    print("-ve")
else:
    print("zero")



