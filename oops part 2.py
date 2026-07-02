#inheritance
#single inheritance

class Car:
    color = "red"
    @staticmethod
    def Start():
        print("the car is starting")
    @staticmethod
    def Stop():
        print("the car is stopped")
class Lamborgini(Car):
    def __init__(self,name):
        self.name = name
l1 = Lamborgini("urus")
l1.Start()
print(l1.color)
    
    
#multilevel inheritance

class Car:
    color = "red"
    @staticmethod
    def Start():
        print("the car is starting")
    @staticmethod
    def Stop():
        print("the car is stopped")
class Lamborgini(Car):
    def __init__(self,name,speed):
        self.name = name
        self.speed = speed
class Urus(Lamborgini):
    def __init__(self, type):
        super().__init__("Lamborgini",800)
        self.type = type
        
c1 = Urus("diesal")
print(c1.Start())
print(c1.type)
print(c1.name)
print(c1.speed)

#multiple inheritance
class A:
    a="welcome to class A"
class B:
    b= "welcome to class b"
class C(A,B):
    c = "thank you for joining class c"
o = C()
print(o.a)
print(o.b)
print(o.c)

#class method
class Student:
    def __init__(self,name,maths,tamil,english):
        self.name = name
        self.maths = maths
        self.tamil = tamil
        self.english = english
    @property
    def average(self):
        return (self.maths + self.tamil + self.english)/3

s1 = Student("rupesh",90,89,78)
print(s1.average)

#polymorphism
print([1,2,3]+[4,5,6])

dunder functions
class complex:
    def __init__(self,real,complex):
        self.real = real
        self.complex = complex
    def showcomplex(self):
        print(self.real,"i +",self.complex,"j")
    def __add__(self,num2):
        newreal = self.real+num2.real
        newcomplex = self.complex+num2.complex
        return complex(newreal,newcomplex)
obj = complex(3,5)
obj.showcomplex()

obj2 = complex(2,4)
obj2.showcomplex()

obj3 = obj+obj2
obj3.showcomplex()