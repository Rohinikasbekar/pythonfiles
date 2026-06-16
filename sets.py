# s1 = {12,13,14,"Rohini",4,4,6,6,True}
# print(s1)
# s1.add("Kasbekar")
# print(s1)
# s1.remove(4)
# print(s1)
# s1.discard("Kasbekar") 
# print(s1)


# Exercise 1: Basic Set Operations

s1 = {12,13,14,"Rohini",4,4,6,6,True}
print(s1)
s1.add("Kasbekar")
print(s1)
s1.remove(4)
print(s1)
s1.discard("Kasbekar") 
print(s1)

# Exercise 2: Clear All Elements

s1 = {12,13,14,"Rohini",4,4,6,6,True} 
s1.clear() 
print(s1)

# Exercise 3: Find the Length of a Set

s1 = {12,13,14,"Rohini",4,4,6,6,True} 
print(len(s1))

# Exercise 4: Check if a Set is Empty

s1 = {12,13,14,"Rohini",4,4,6,6,True}
if len(s1) == 0: 
    print("Set is empty") 
else: 
    print("Set is not empty")

# Exercise 5: Union of Sets

s1 = {1, 2, 3} 
s2 = {3, 4, 5} 
union_set = s1|s2
print(union_set)

# Exercise 6: Intersection of Sets

s1 = {1, 2, 3, 4} 
s2 = {3, 4, 5, 6} 
intersection_set = s1 & s2 
print(intersection_set)

# Exercise 7: Difference of Sets

s1 = {1, 2, 3, 4, 8} 
s2 = {3, 4, 5, 6, 8} 
diffrence_set = s1 & s2 
print(diffrence_set)

# Exercise 8: Symmetric Difference

s1 = {1, 2, 3, 4} 
s2 = {3, 4, 5, 6}  
print(s1.symmetric_difference(s2)) 

# Exercise 9: Find Max and Min

s1 = {15, 8, 25, 3, 40} 
print(max(s1)) 
print(min(s1)) 

# Exercise 10: Sum of Set Elements

numbers = {10, 20, 30, 40} 
print(sum(numbers))

# Exercise 11: Add a List of Elements

s1 = {1, 2, 3} 
s2 = [4, 5, 6] 
s1.update(s2) 
print(s1)
