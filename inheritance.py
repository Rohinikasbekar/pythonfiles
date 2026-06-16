class Animal:
    def speak(self):
        print("Amimal speaks")

class Dog(Animal):
    def speak(self):
        print("Dog barks")
    
dog = Dog()
dog.speak()


class A:
    a=22
class B(A):
    b=33
class C(B):
    c=44
obj=C()
print(obj.a)
print(obj.b)
print(obj.c)


class A:
    a=22
class B:
    b=33
class C(B,A):
    c=44
obj=B()
#print(obj.a)
print(obj.b)
#print(obj.c)

