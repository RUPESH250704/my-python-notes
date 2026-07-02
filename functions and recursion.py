#functions

def sum(a,b):
    c = a+b
    return c
result = sum(10,5)
print(result)

def sum(a,b):
    c = a+b
    print(c)
    
sum(2,3)

def avg_3_numbers(a,b,c):
    avg = (a+b+c)/3
    print(avg)

avg_3_numbers(10,20,30)

def factorial(n):
    if n == 0:
        print(1)
    else:
        fact = 1
        for i in range(n):
            fact = fact*n
            n = n-1
        print(fact)

factorial(4)

def evenodd(a):
    if(a%2==0):
        print("even")
    else:
        print("odd")

evenodd(10)

def show(n):
    if(n==0):
        return 1
    print(n) 
    show(n-1)

show(5)

def naturalsum(n):
    if (n==0):
        return 0
    else:
        return n + naturalsum(n-1)

ans = naturalsum(5)
print(ans)
        
        

list = [34,22,13,45,64,67,89,37]
def show(list,index):
    if (index==len(list)):
        return 
    print(list[index])
    show(list,index+1)


ans = show(list,0)
print(ans)