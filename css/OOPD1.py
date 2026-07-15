'''
POP : Procedural Oriented Programming :  SYstematic RUles ;
OOP : Object Oriented Programming : Real Life Concepts 

OOP is a paradigm in which we introduce real life entitites in programming world .
-TO Make Our COde Reusable 
-DRY Principle DOnt Repeat YOurself

Six Pillars : 
- Classes 
- Objects
- Inheritance
- POlymorphism
- Encapsulation
- Abstraction
'''
  
# Classes and Objects : 
'''
Class is the blueprint of the object which holds the attributes and instances of the object.
A class can have multiple object.

To create class we declare a class using class keyword.
We Can not instantiate a class Directly .
'''

# Attributes 

# Declaring a CLass
class Car:
    name="Tata"                 #Variables declared inside class are reffered as Attributes.
    engine="BS6"
    model=2026

    # Instance 
    def details(self):
        print("I am a INstance of Car Class")
    # Ek class ke pass do cheeze hoti hai Attributes and Instances Dono Ek saath bhi ho skte hai .

# Object : 
obj=Car()
print(obj.name)
print(obj.engine)
print(obj.model)
obj.details()

obj1=Car()
obj1.name="Hynudai"
print(obj1.name)

# Self Parameter : 
name="Company"
class Car:
    name="Tata"                 
    engine="BS6"
    model=2026

    # When we declare a function one parameter is defaultly passed that is known as Self Parameter.
    def details(self):
        print("I am a INstance of Car Class")

    def details2(self):
        print("Company Name is : ",name)
        print("Company Name is : ",self.name)

    def details3(self,price):               #price : Instance Variable
        self.price=price
        print("Price : ",price)

    def details4(self):               #price : Instance Variable
        print("Price : ",self.price)

obj=Car()
# obj.details()
obj.details2()
obj.details3(35000)
obj.details4()