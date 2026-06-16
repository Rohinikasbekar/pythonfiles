a=4
if a>=5:
    print("A is greater than or equal to 5")
else:
    print("A is not greater than or equal to 5")


##################

age=20
if age>=18:
    print("You are eligible for vote")
else:
    print("You are not eligible for vote")



##########################


age=int(input("Enter the age: "))
if age>=21:
    print("You are eligible for participate")
else:
    print("You are not eligible for participate")


# WAP to print Grades:
# Grade A: if marks is between 76 and 100
# Grade B: if marks is between  51 and 75
# Grade C: if marks is between 26 and 50
# Grade D: if marks is between 0 and 25

marks = int(input("Enter marks: "))

if marks >= 76 and marks <= 100:
    print("Grade A")

elif marks >= 51 and marks <= 75:
    print("Grade B")

elif marks >= 26 and marks <= 50:
    print("Grade C")

elif marks >= 0 and marks <= 25:
    print("Grade D")

else:
    print("Invalid marks")


# Write a Python program to check if a number is positive, negative, or zero.

num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")

elif num < 0:
    print("Negative number")

else:
    print("Zero")


# Write a Python code to check if a number is even or odd

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")

else:
    print("Odd number")

# Write a Python program to find the maximum of three numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Maximum number is:", a)

elif b >= a and b >= c:
    print("Maximum number is:", b)

else:
    print("Maximum number is:", c)


# Write a program to check whether 10 is divisible in both 2 and 4 in if else statement

num = 10

if num % 2 == 0 and num % 4 == 0:
    print("10 is divisible by both 2 and 4")
else:
    print("10 is not divisible by both 2 and 4")


# write a program in greatest of 3 number a = 10,b =27,c = 6

a = 10
b = 27
c = 6

if a > b and a > c:
    print("a is greatest")
elif b > a and b > c:
    print("b is greatest")
else:
    print("c is greatest")


# Write a program to check whether 8 is divisible in either 3 or 4 in if else statement

num = 8

if num % 3 == 0 or num % 4 == 0:
    print("8 is divisible by either 3 or 4")
else:
    print("8 is not divisible by either 3 or 4")