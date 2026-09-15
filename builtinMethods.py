from functools import reduce

myNumbers = [1,2,3,4,5]
def square(a):
    return a * a

squaredData = map(square, myNumbers)
print(list(squaredData))


# lambda arguments: expression

res = map( lambda a : a * a , myNumbers )
print(list(res),"resss")


list2 = [34,76,23,11,55,78,2]

def evenNum(x):
    return x % 2 == 0

filteredData = filter(evenNum,list2)
print(list(filteredData))


reducedData = reduce(lambda acc, cur : acc + cur , myNumbers,2)
print(reducedData,"data")