# from abc import ABC,abstractmethod

# class camera(ABC):
#     @abstractmethod
#     def capture(self):
#         pass

# class mobile(camera):
#     def capture(self):
#         print("Camera opens")
#         print("Captures the picture")

# m=mobile()
# m.capture()

# from abc import ABC,abstractmethod

# class delivery(ABC):
#     @abstractmethod
#     def deliver(self):
#         pass

# class Swiggy(delivery):
#     def deliver(self):
#         print("Food is delivered through Swiggy")   

# class Zomato(delivery):
#     def deliver(self):
#         print("Food is delivered through Zomato")

# S=Swiggy()
# S.deliver()

# Z=Zomato()
# Z.deliver()


from abc import ABC,abstractmethod

class animal(ABC): #abstract class
    @abstractmethod #abstact method
    def sound(self):
        pass
class dog(animal): #child class
    def sound(self):
        print("Dog barks")
d=dog()
d.sound()


