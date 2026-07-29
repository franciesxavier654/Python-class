courseName = "Python"

print(courseName)
print(len(courseName))
print(courseName.upper())
print(courseName.lower())
print(courseName.casefold())

userName = "   demo    "
print(userName)
print(userName.strip())
print(userName.lstrip())
print(userName.rstrip())
print(courseName.count("y"))
print(userName.startswith("d"))
print(courseName.startswith("P"))
print(courseName.endswith("n"))

aboutPython = "Python has a vast collection of built-in string methods to manipulate and analyze text"

print(aboutPython.title())
print(aboutPython.swapcase())
javacourse = courseName.replace("Python","Java")
print(javacourse)

print(courseName.index("t"))
