# used to store multiple values in a single variable name

# ordered, indexed, mutable, allow duplicates

myList = [10,20,30,40,50,60,20]
print(myList)

listConst = list((1,435,723,72,2,8,10))
print(listConst)
print(type(listConst))

listUser = ["aaa",31,"aaa@gmail.com",93857892,True]
print(listUser)

# accessing
print(myList[3])
print(myList[-2])

#Modifying Items
myList[2] = 300
print(myList)

# check length
print(len(myList))

# methods

# used to add one item in the last index
myList.append(100)
print(myList)


#nserts an item at a specific position, shifting everything else.
myList.insert(2,1000)
print(myList)

myList.extend(listUser)
print(myList)

# pop()

# Removes and returns the item at a specific index (removes the last item if left blank)

# myList.pop()
# print(myList,"pop()")

myList.pop(2)
print(myList,"pop()")

# remove()
# Deletes the first occurrence of a specific value from the list.

myList.remove(20)
print(myList,"remove()")

# sort()
#  Reorders the elements in the list alphabetically or numerically in place.
listConst.sort()
print(listConst)




#

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
extractedData = thislist[2:6]
print(extractedData,"extractedData")

extract2 = thislist[4:]
print(extract2,"extract2")

extract3 = thislist[:4]
print(extract3,"extract3")

print(myList,"final mylist")

# for i in myList:
#     print(i)


# numberData = [12,6,2,67,23,10]
# for n in numberData:
#     if n >= 10:
#         print(n)


# numbers = [700, 45, 25, 89, 69]

# largest = numbers[0]
# second = numbers[0]

# for i in numbers:
#     if i > largest:
#         second = largest
#         largest = i
#     elif i > second and i != largest:
#         second = i

# print("Second largest number =", second)


# # 18. Write a Python program to find the second
# # largest number in a list using loops.
my_list = [7,3,2,4,6]
if my_list[0] > my_list[1] :
    largest = my_list[0]
    second_largest = my_list[1]
else :
    largest = my_list[1]
    second_largest = my_list[0]
my_list.remove(my_list[0])
my_list.remove(my_list[0])
for i in my_list :
    if i > largest :
        second_largest = largest
        largest = i
    elif i > second_largest :
        second_largest = i
print(f"\nThe second largest number is '{second_largest}'\n")