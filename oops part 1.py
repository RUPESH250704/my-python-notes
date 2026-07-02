class Student:
    college_name = "vit university"   #class attribute
    def __init__(self,fullname,age,marks):
        self.name = fullname            #object attribute
        self.age = age
        self.marks = marks
        
    
s1 = Student("rupesh",99,98)
print(s1.name)
print(s1.age) #calling object attribute using object
print(s1.marks)
print(s1.college_name) #calling class attribute using object
print(Student.college_name) #calling class attribute using class name


class Student1:
    def __init__(self,name,tamil,english,maths):
           self.name = name
           self.tamilmarks = tamil
           self.englishmarks = english
           self.mathsmarks = maths
    def avgmarks(self):
        marks = (self.tamilmarks+self.englishmarks+self.mathsmarks)/3
        print(marks)
        
s1 = Student1("rupesh",87,99,98)
s1.avgmarks()
    
    
class account:
    def __init__(self,balance,accountnumber):
        self.balance = balance
        self.acc = accountnumber
    def debit(self,amount):
        self.balance = self.balance-amount
        print(self.balance)
        #return self.balance
    def credit(self,amount):
        self.balance = self.balance+amount
        print(self.balance)
        #return self.balance
a1 = account(10000,1234)
a1.debit(200)
a1.credit(400)