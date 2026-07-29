# operators

# arimetic operator (  +, - , * , / , % , // , **)

print(10 + 6)

a = 100
b = 200
print(a + b)
print( b - a)
print( 10 * 2)
print(10/2)
print( 10 // 2)  # floor division
print(10 % 2)   # return the remainder
print(2 ** 4)  # 2*2*2*2

# assignment operator ( = ,  += , -= , *= , /= , %= , //= , **=)

x = 10

# +=   ( addition assignment)
x += 3   # x = x + 3      x = 10 + 3
print(x)

x -= 2     # x = x - 2      x = 13 - 2
print(x)

x *= 2    #  x = x * 2     x = 11 * 2
print(x)


# comparison operator (  < , > , <= , >= , ==, != )
# always returns the bool ( True, False ) values

print( 20 < 50)  # True
print (1 > 0)       # True
print( 100 > 200)   # False

print( 100 == 100)   # True
m = 35
n = 45
print( m == n)

print( 5 >= 5)   # True
print(70 <= 70)  # True
print( 300 >= 299 ) # True
print( m >= n)   # False

print( m != n )  # True

# logical operator( AND, OR, NOT )

# AND
##print( True and False , "And Output")
##print((10 > 3) and (False))
##print((10 > 3) or (False))
##print(not True)
##print(not(100 <= 100))
##
##print(not True and False or True)
##
##userName = input( "Enter Your Name: ")
##print(userName)
##
##m = int(input("Enter m Value: "))
##n = int(input("Enter n Value: "))
##print(type(m))
##print( m + n )
##print( m > n)
##
##firstName = input("Enter ur FName: ")
##lastName = input("Enter ur LName: ")
##print(firstName + lastName)


# membership operator ( in, not in)

name = "iswarya"
print("s" in name,"membership")
print("S" in name,"membership")

myNumbers = [12,56,2,8,278,239]
print(56 in myNumbers,"mem")
print(10 not in myNumbers)













