# a=1
# while a<=5:
#     print("Uncodemy")
#     a+=1

# Exercise 1: Print first 10 natural numbers using while loop
# a = 1
# while a <= 10:
#     print(a)
#     a += 1


# Exercise 2: Calculate sum of all numbers from 1 to a given number
# a=1
# sum=0
# n=int(input("enter the number "))
# while a<=n:
#     sum+=a
#     a+=1
# print(sum)


# Exercise 3: Print multiplication table of a given number

# a = 1
# n=int(input("Enter the number "))
# while a <= 10:
#     mul = n * a
#     # print(mul)
#     print(n, "x" ,a, "=", mul)
#     a += 1


# Exercise 4: Display numbers from a string using a loop
# a=input("Enter a string ")
# i=0
# while i<len(a):
#     print(a[i],end=" ")
#     i+=1


# Exercise 5: Count the total number of digits in a number

a=int(input("Enter a number"))
count=0
#  012345
while a>0:
    count+=1
    a//=10
print(count)
