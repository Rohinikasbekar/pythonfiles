# Exercise 1: Basic Tuple Operations
# Purpose: This exercise introduces you to the fundamental building blocks of 
# working with tuples: creating them, retrieving individual elements using index 
# positions, and measuring their size using len(). These are the first skills you
#  need before working with any tuple-based data.

a = (1,2,3,"Rohini",True)
print(a)

print(a[0]) 
print(a[3]) 
print(a[::-1])
print("Length:", len(a))


# Exercise 2: The Trailing Comma

a = (1,2,3,)
print(a) 
print(type(a)) 

b = (5) 
print(b)  # Without comma 
print(type(b))


# Exercise 3: Tuple Repetition

t = (1, 2, 3) 
result = t * 3 
print("Repeated Tuple:", result)


# Exercise 4: Tuple Concatenation

t1 = (1, 2, 3)
t2 = (4, 5, 6)
result = t1 + t2
print("Concatenated Tuple:", result)

# Exercise 5: Tuple Slicing

# Tuple slicing 
k = (1,2,3,"Rohini",True)
print( k[:3]) 
print(k[3:]) 
print(k[1:5])

# Exercise 6: Tuple Reversal

z = (1, 2, 3, 4, 5) 
print(z[::-1])

# Exercise 7: Counting

x = (1,2,3,2,4,2,5,3,2,2,3,2,4) 
print( x.count(2) )


# Exercise 8: Tuple Unpacking

r = ("Rohini", 29, "India") 
name, age, country = r 
print(name,age,country)

# Exercise 9: The Swap Trick

a = 10 
b = 20 
a, b = b, a 
print(a,b) 
print(b,a)

# Exercise 10: Nested Tuple Access

n = ((1,2,3), (3,4,5), (6,7,8)) 
#       0       1       2   
#     0 1 2    0 1 2    0 1 3
print(n[0]) 
print(n[1][1]) 
print(n[2][2])