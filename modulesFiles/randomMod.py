import random
from collections import Counter, deque
import math
# generates random values from 0 to 1 (float values)
print(random.random())

# Returns a random integer between a and b inclusive.
print(random.randint(1,10))

#The randrange() method returns a randomly selected element from the specified range.
print(random.randrange(2,50,5))

# Returns a random floating-point number between a and b
print(random.uniform(3,8))


myList = ["aaa","bbb","ccc","ddd"]

# Selects and returns a single random element from a non-empty sequence.
print(random.choice(myList))


# Selects N elements from a sequence with replacement (elements can be picked more than once).
print(random.choices(myList, k=2))


#Selects N unique elements from a sequence without replacement.
print(random.sample(myList,k = 2))


# it changes the original seq
random.shuffle(myList)
print(myList)

myNumbers = [1,5,4,5,1,8,8,4,4,9,2,2,6,1,1,5]
print(Counter(myNumbers))

# d = deque([1, 2, 3])
# deque.append(5)
# print(d)

d = deque([2, 3])
d.append(4)      # deque([2, 3, 4])
d.appendleft(30)   # deque([30,2,3,4])
print(d)

d.pop()
d.popleft()
print(d)


print(math.sqrt(16))
print(math.pi)
print(math.ceil(5.4))  # ceil 
print(math.floor(5.7))
print(math.factorial(5))
print(math.trunc(6.7))  # like floor
print(math.fabs(10))