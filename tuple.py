# tuple - used to store multiple values in a single varibale

# ordered, indexed, immutable, allow duplicates

myTuple = (10,20,30,40,30)
print(type(myTuple))
print(myTuple)

countedValue = myTuple.count(30)
print(countedValue,"count")

indexData = myTuple.index(30)
print(indexData,"index")

tupleToList = list(myTuple)
print(tupleToList)

print(myTuple[1:])
print(myTuple[:3])
print(myTuple[1:4])


tuple2 = ("aaa",)
print(type(tuple2))

tuple3 = (100)
print(type(tuple3))