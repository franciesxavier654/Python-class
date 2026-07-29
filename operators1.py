# operators

# 1. arithmetic ( +, -,*, /, %,**)

print(10 + 28)

x = 15
y = 10
print(x + y)
print(x - y)
print(x * 4)
print(10 / 2)
print(10 % 2)
print(2 ** 4)

# assignment operator ( =, +=, -=, *=, /=, %=)

x += 4       # x = x + 4
print(x)

x -= 2
print(x)

# comparison - always returns the Bool

# ( ==, !=, >, >=, < , <=)
print(10 == 10)
print(x == y)
print( x != y)

print( x > y)
print( x < 5)
print(100 >= 20)
print(100 >= 100)
print(y <= 10)
print( x <= y)


# logical ( AND, OR, NOT)

print( True and False, " logical AND")
print( x > y and y < 18)

print(False or False)
print( x > 50 or 100 > y)

print(not True)
print(not x > y)


# membership operator ( in, not in )
numbers = [1,2,3,4,6,7,8]
print(2 in numbers," membership")
print(20 in numbers," membership")

courseName = "Python"
print("m" in courseName)
print("S" not in courseName)
print("p" not in courseName)

# identity operator ( is , is not )

a1 = [1,2,3]
a2 = [1,2,3]
a3 = a1
print(a1 == a2," identity")
print(a1 is a2 ," identity")
print(a1 is a3 ," identity")
print( a1 is not a2)










