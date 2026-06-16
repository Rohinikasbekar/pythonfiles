n=int(input("enter the number "))
sum = 0
for i in range(1,n+1):
    sum+=i
    print(sum)

# Exercise 1: Print first 10 natural numbers using for loop

for i in range(10):
    i+=1
    print(i)


# Exercise 2: Calculate sum of all numbers from 1 to a given number

n=int(input("enter the number "))
for i in range(1,11):
    sum=n+i
    print(n,"+",i,"=",sum)


# Exercise 3: Print multiplication table of a given number

n=int(input("enter the number "))
for i in range(1,11):
    mul=n*i
    print(n,"x",i,"=",mul)


# Exercise 4: Count the total number of digits in a number

n=int(input("enter the number "))
count=0
for i in str(n):
    count+=1
    print("total number of digits=",count)

# Exercise 5/6:Display the number from -10 to -1 and then done after for loop

for i in range(-10,0):
    print(i,end=" ")
print("Done")