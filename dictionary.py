d1={
    "Fname" : "Rohini",
    "Lname" : "Kasbekar",
    "Age" : 29
}
print(d1)
print(d1["Age"])
d1["location"]="Pune"
print(d1)
del d1["Age"]
print(d1)
d1["Location"]="Mumbai"
print(d1)



# Exercise 1: Basic Dictionary Operations

d1={
    "Fname" : "Rohini",
    "Lname" : "Kasbekar",
    "Age" : 29
}
print(d1)
print(d1["Age"])
d1["location"]="Pune"
print(d1)
del d1["Age"]
print(d1)
d1["Location"]="Mumbai"
print(d1)

# Exercise 2: Dictionary Operations

d1={
    "Fname" : "Rohini",
    "Lname" : "Kasbekar",
    "Age" : 29
}
print(len(d1)) 
print("Fname" in d1) 
d1.pop("Age") 
print(d1)


# Exercise 3: Dictionary from Two Lists

keys = ["name", "age", "city"] 
values = ["Rohini", 29, "Pune"] 
print(dict(zip(keys, values)))

# Exercise 4: Clear Dictionary

d1 = {
    "name": "Rohini",
    "age": 29
}
d1.clear()
print(d1)

# Exercise 5: Merge Dictionaries

d1 = {
    "name": "Rohini",
    "age": 29
}
d2 = {
    "fname": "Danny",
    "age1": 30
}
d3 = {**d1,**d2}
print(d3)

d1.update(d2)
print(d1)

# Exercise 6: Access Nested Dictionary
person = {
    "name": "Carol", 
    "address": {
        "city": "Paris", 
        "zip": "75001"
    }
}

print(person["address"]["city"])
print(person["address"]["zip"])


# Exercise 7: Access ‘history’ Key From a Nested Dictionary

student = {
    "name": "Dave", 
    "grades": {
        "math": 88, 
        "science": 92, 
        "history": 75
    }
}

print(student["grades"]["history"])

# Exercise 8: Initialize Dictionary with Default Values

keys = ["math", "science", "english", "history"] 
default = 0
result = dict.fromkeys(keys, default)
print(result)


# Exercise 9: Rename a Key of Dictionary

d1 = {
    "name": "Rohini",
    "age": 29
}
d1["student_name"] = d1.pop("name")
print(d1)

# Exercise 10: Delete a List of Keys

d1 = {
    "fname": "Rohini",
    "lname": "Kasekar",
    "age": 29,
    "city": "Pune",
}
d2 = ["age", "city"]
for key in d2:
    d1.pop(key)
print(d1)