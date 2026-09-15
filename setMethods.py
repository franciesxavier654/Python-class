# mySet = { 1,2,3,4,5,6,7,8,9,10,5}
# print(type(mySet))
# print(mySet)

# unordered, unidexed, does not allow duplicates,mutable
# set1 = {"aaa","bbb","ccc","ddd"}
# print(set1)
# print(len(set1))

# for i in set1:
#     print(i)

# a={1,2,3,4}
# b={2,6,4}
# b.intersection_update(a)
# print(b)

# # difference
# a = {1,2,3,4}
# b = {3,4,5,6}

# a.symmetric_difference_update(b)
# print(a)

#isdisjoint

# a = {1,2,3}
# b = {5,4,6}

# print(a.isdisjoint(b))


# #issubset
# #true statement
# a = {1,2,3}
# b = {1,2,3,4,5}

# print(a.issubset(b))
#  #false statement
# c = {1,2,3}
# d = {2,3,4,5}
# print(c.issubset(d))


#issuperset

a = {1,2,3,4,}
b = {1,5}

print(a.issuperset(b))