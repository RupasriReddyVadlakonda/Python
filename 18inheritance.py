# Inheritance : When a class derives from another class it is called inheritance. The child class inherits all the properties and methods from the parent class.]

'''Single Inheritance: A child class inherits from a single parent class.
Multiple Inheritance: A child class inherits from more than one parent class.
Multilevel Inheritance: A class inherits from a child class, creating a multi-level hierarchy.
Hierarchical Inheritance: Multiple child classes inherit from a single parent class.
Hybrid Inheritance: A combination of two or more types of inheritance.'''


class Student:   # super class or parent class
    def __init__(self,n,i):
        self.name=n
        self.id=i
    def hero(self):
        print("I am a Hero")
    def __str__(self):
        return f"{self.name} : {self.id}"
class User(Student):  # sub class or child class
    def __init__(self,n,i,dept):
        super().__init__(n,i)
        self.dept=dept
    def __str__(self):
        return f"{super().__str__()} : {self.dept}"
s1 = User("Rupa sri", 101, "AIML")
print(s1)
s1.hero()

# str : when we print the object it will call the str method and return the string representation of the object
# s1 is the reference variable which is pointing to the object of the User class

'''class father:   # Super class
    def __init__(self):
        print("Father class constructor")
        self.money = 150000
    def home(self):
        print("G+2 Apartment")
class son(father):   # Child class
    def __init__(self):
        print("Son class constructor")
        self.amount= 100000
obj = son()
print(obj.money) '''  # we will get an error

class father:    # Super class
    def __init__(self):
        print("Father class constructor")
        self.money = 150000
    def home(self):
        print("G+2 Apartment")
class son(father):    # Child class
    def __init__(self):
        super().__init__()
        print("Son class constructor")
        self.amount= 100000
obj = son()
print(obj.money) 
print(obj.amount)
print(obj.home())

print("\n")


class father:    # Super class
    def __init__(self):
        print("Father class constructor")
        self.money = 150000
    def home(self):
        print("G+2 Apartment")
class son(father):  # Child class
    pass
obj = son()
print(dir(obj))
print(obj.money)
print(obj.home())


# Multiple Inheritance
class Father:
    def __init__(self):
        print("Father class constructor")
        self.money = 150000
    def home(self):
        print("G+2 Apartment")
    def vehicles(self):
        print("Car, Bike")
class Mother:
    def __init__(self):
        print("Mother class constructor")
        self.jewllery = 15
    def food(self):
        print("Mum cooks delicious food")
class child(Father, Mother):
    pass
c = child()          # Priority is given from left to right 
print(dir(c))
print(c.money)
'''print(c.jewllery) '''   #   this will give an error because the constructor of mother class is not called
# class child(Mother,Father):    now we can access the jewllery attribute because mother constructor is being called
#    pass
print(c.vehicles())
print(c.home())
print(c.food()) 



# Multilevel Inheritance
class A:
    def test(self):
        print("Class A method")
class B(A):
    def demo(self):
        print("Class B method")
class C(B):
    def sample(self):
        print("Class C method")
obj = C()
print(dir(obj))
obj.test()


class A:
    def test(self):
        ("Python Programming")
class B(A):
    def demo(self):
        print("Hello World!")
class C(B):
    def hero(self):
        print("Welcome to our session")
object = C()                    
print(dir(obj))
obj.test()

class A:
    def test(self):
        print("Hello World!")
    def demo(self):
        print("Welcome to python")
class B(A):
    pass
class C(A):
    pass

print("\n")

 # Hybrid Inheritance 
class Dog:
    def speak(self):
        print("Dog will bark")
class Human:
    def speak(self):
        print("They are shouting")
l = []
l.append(Dog())
l.append(Human())
for obj in l:
    obj.speak() 


