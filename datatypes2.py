# int, str, float, bool, complex, list, tuple, dict, set, range

n1 = 1000
print(type(n1))

courseName = 'python'
print(type(courseName))

height = 5.6
print(type(height))

active = True
print(type(active))

myList = [10,20,30,40]
print(type(myList))

myTuple = ("aaa",2,960850435)
print(myTuple)
print(type(myTuple))

mySet = { 1,2,3,4,6}
print(mySet)
print(type(mySet))

myDict = {
    "name":"aaa",
    "email":"aa@gmail.com"
}
print(myDict)
print(type(myDict))

# camel case
userName = "raghu"

# pascal case
CollegeName = "SMVEC"

#snake case
date_of_birth = "2010-10-10"


# membership and identity operator ( always returns the True, False)

# membership  ( in, not in)

print("g" in userName)
print("w" in userName)

l1 = [1,2,3,10]
# l2 = [3,7,6,9]
print( 3 in l1)
print(10 not in l1)


# identity operator ( is, is not )

list1 = [1,2,3]
list2 = [1,2,3]
print(list1 == list2) 
print(list1 != list2)
print(list1 is list2)

list3 = list1
print(list3 is list1)
print(list3 == list1)

print(list1 is not list2)



# type casting or convertion
# implicit ( automatic )
# explicit  ( manually )



# implicit ( automatic )
n = 100
m = 3.6
y = n + m
print(y)
print(type(y))

isPass =  True
result = n + isPass
print(result)


# explicit  ( manually )
amount1 = "1000"
amount2 = 6000
totalAmount =int(amount1)  + amount2
print(totalAmount)

boolToStr = str(isPass)
print(boolToStr, "boolToStr")
print(type(boolToStr))



# list to tuple

listToTuple = tuple(list1)
print(listToTuple)
print(type(listToTuple))