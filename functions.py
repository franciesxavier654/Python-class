##def myFunc():
##    print("function is working.....")
##    a = 10
##    b = 20
##    print(a + b)
##
##myFunc()

# arguments and parameter


##def add(x,y):
##    print(x)
##    print(y)
##    z = x + y
##    print(z)
##
##add(2,5)

# name = input("Enter your Name: ")






# name = "demo"

# def displayName(n1):
#     print("before the return keyword")
#     return n1
#     print("after the return keyword")

# print(displayName(name))



# def square(n):
#     return n * n

# # print(square(5))
# result = square(5)
# print(result)


# def f1(a,b,c,d=0):
#     print(c)
#     print(a + b + c + d)


# f1(10,20,30,40)



# *args


# def f2(*nums):
#     print(nums)
#     sum = 0
#     for i in nums:
#         sum += i
#     return sum

# print(f2(10,20,30,40))
# print(f2(47,39,10,69,2189,3873))


# def f3(a,b, *n):
#     print(a)
#     print(b)
#     print(n)

# f3(1,2,3,4,5,6,7)


# lambda arguments: expression


# def square(a):
#     return a * a

# print(square(10))


# square_lambda = lambda a : a * a

# print(square_lambda(5))

def decorator(func):
    def wrapper():
        print("Before calling the function.")
        func()
        print("After calling the function.")
    return wrapper


def greet():
    print("Hello, World!")
# greet()


greet = decorator(greet)
greet()