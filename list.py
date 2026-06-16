## List

fruits = ["apple","banana","cheery"]
print(fruits[0])
fruits.append("orange")
print(fruits)

#####################

## Slicing

squares = [x**2 for x in range(5)]
print(squares)


##################################

## Sorting and reversing:

number = [4,5,6,3,8,0,9,1,2]
number.sort()
print(number)

number.reverse()
print(number)


####################################

a = [12,12.5,"Uncodemy",True,12]
##            01234567
##   1   2      3        4    5

print(a[1])
print(a[2][3])
print(a[1:4])
a.reverse()
print(a)
print(a[::-1])

#################################################

# Access the third element of a list
# List Length: Print the total number of items
# Check if the list is empty

number = [10, 20, 30, 40, 50]

print("Third element:", number[2])
print("List length:", len(number))
if len(number) == 0:
    print("The list is empty")
else:
    print("The list is not empty")


############################################################


list = [100, 150, 250, 400, 500]

# Change Element: Change the second element of a list to 200 and print the updated list.
list[1] = 200
print("After changing second element:", list)

# Append Element: Add 600 o the end of a list and print the new list.
list.append(600)
print("After appending 600:", list)

# Insert Element: Insert 300 at the third position (index 2) of a list and print the result.
list.insert(2, 300)
print("After inserting 300 at index 2:", list)

# Remove Element (by value): Remove 600 from the list and print the list.
list.remove(600)
print("After removing 600:", list)

# Remove Element (by index): Remove the element at index 0 from the list print the list.
list.pop(0)
print("After removing element at index 0:", list)

########################

#Exercise 1. Perform Basic List Operations
fruits = ["apple","banana","cheery"]
print("List:",fruits)
print("first Element:",fruits[0])
print("Last Element:", fruits[-1])
print("Length of List:", len(fruits))

############################

##Exercise 2. Perform List Manipulation
numbers = [1, 2, 3, 4]
numbers.append(5)
numbers.insert(1, 10)
numbers.remove(3)
print("Updated List:", numbers)

##################################

##Exercise 3. Sum and Average of All Numbers in a List
numbers = [10, 20, 30, 40, 50]

total = sum(numbers)
average = total / len(numbers)

print("Sum:", total)
print("Average:", average)

################################


##Exercise 4. Find Maximum and Minimum from List

numbers = [12, 45, 7, 89, 23]

print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

##############################

##Exercise 5. Calculate the Product of All Elements

numbers = [1, 2, 3, 4]
product = 1

for i in numbers:
    product *= i
print("Product:", product)

#################################

##Exercise 6. Count Even and Odd Numbers
numbers = [1, 2, 3, 4, 5, 6]
even = 0
odd = 0
for i in numbers:
    if i % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even Numbers:", even)
print("Odd Numbers:", odd)

###################################

##Exercise 7. Reverse a List

numbers = [1, 2, 3, 4, 5]
numbers.reverse()

print("Reversed List:", numbers)

####################################

##Exercise 8. Sort a List of Numbers

numbers = [50, 10, 40, 20, 30]
numbers.sort()

print("Sorted List:", numbers)

######################################

##Exercise 9. Create a Copy of a List

numbers = [1, 2, 3, 4]

copy_list = numbers.copy()
print("Original List:", numbers)
print("Copied List:", copy_list)

#######################################

##Exercise 10. Combine Two Lists

list1 = [1, 2, 3]
list2 = [4, 5, 6]

combined = list1 + list2
print("Combined List:", combined)


