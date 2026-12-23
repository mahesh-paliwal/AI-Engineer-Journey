from abc import ABC, abstractmethod

# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass

# class Dog(Animal):

#     def sound(self):
#         print("Dog braks")

# dog1 = Dog()

# dog1.sound()

# ------------------------------------------

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):

    def area(self):
        length = 10
        width = 5

        area = length * width

        print("Rectangle of area:", area)

rectangle1 = Rectangle()

rectangle1.area()