class A:
    userName = "test name"  # attributes

    def __init__(self,name, age):
        self.name = name
        self.age = age

        print("Name is ", self.name)

    def f1(self):
        print("function is working..")
# myObj = A()
# print(myObj.userName)
# print(myObj.f1())

myObj2 = A("aaa",10)

