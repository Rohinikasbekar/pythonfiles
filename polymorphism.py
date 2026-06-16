class Cat:
    def speak(self):
        print("Meow")

class Dog:
    def speak(self):
        print("Woof")

animal = [Cat(),Dog()]

for animals in animal :
    animals.speak()

