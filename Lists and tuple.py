marks = [23,45,22,12,43,56,76,89,90,34]
print(marks[0])
print (len(marks))

student = ["rupesh",25,6.1,True]
print(student)
#list are mutable (can be changed)
student[0] = 'Raventh'
print(student)
num =[2,4,1,3,6,8,7]
num.sort()


print(num)
num.sort(reverse =True)
print(num)
num.append(5)
print(num)
num.insert(3,5)
print(num)
num.remove(5)
print()


list =[1,2,3,2,1]
listb = list.copy()
listb.reverse()
if(list == listb):
    print("palindrome")
    
tuple = ('c','d','a','b','a','c','a')
print(tuple.count('a'))

list = [23,45,22,12,43,56,76,89,90,34]
print(list)