def greet(name):
    return"hello," + name
print(greet("Alice"))


def a():
    print("Rohini")


a()
def b(num,x,y):
    print(num,x,y)
b("fun",55,8.9)


def add(a, b):
    return a + b
print(add(5, 7))


def add(a, b):
    print(a + b)
add(5, 7)



# 1. Write a Python function to find the maximum of three numbers.

def max(a, b, c): 
    if a >= b and a >= c: 
       print("a is greater than b and c", a)
    elif b >= a and b >= c: 
         print("b is greater than a and c", b)
    else: 
        print(c)  
max(10, 25, 15)

# 2. Write a Python function to sum all the numbers in a list.

list = [1, 2, 3, 4, 5] 

def sum(numbers): 
    total = 0 
    for num in numbers: 
        total = total + num 
    return total 

print(sum(list))

# 3. Write a Python function to multiply all the numbers in a list.

list = [1, 2, 3, 4] 

def mul(numbers): 
    result = 1 
    for num in numbers: 
        result = result * num 
    return result 
  
print(mul(list))

# 4. Write a Python function to calculate the factorial of a number 
#     (a non-negative integer). The function accepts the number as an argument.

def factorial(n): 
    fact = 1 
    for i in range(1, n + 1): 
        fact = fact * i 
    return fact 
    
print(factorial(5))

# 5. Write a Python program to print the even numbers from a given list

def even(numbers): 
    for num in numbers: 
        if num % 2 == 0: 
            print(num) 
           
list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 
even(list)
