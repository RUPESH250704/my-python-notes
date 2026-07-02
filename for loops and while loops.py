# while loops


n=3
i=1
while i<=10:
    print(n*i)
    i+=1

list = [1,4,9,16,25,36,49,64,81,100]
i = len(list)
n=0
while n<i:
    print(list[n])
    n+=1
    i



list = [1,4,9,16,25,36,49,64,81,100]
i=0
while i<len(list):
    if(list[i]==36):
        print("found")
    i+=1
    
list = ("apple","orange","grape","lemon","banana")

for el in list:
    print(el)

str ="hello world"
for char in str:
    print(char)
    

num = 10
sum = 0
for i in range(num):
    sum = sum + i
print(sum)

num = 10
sum = 1
for i in range(1,num+1):
    sum = sum * i 
print(sum)