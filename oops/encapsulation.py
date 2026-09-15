# public class
# class student:
#     def __init__(self,name):
#         self.__name="janani"
# obj=student()
# print(obj.__name)

class employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary
emp=employee("aaa",50000)
print(emp.name)
print(emp.__salary)