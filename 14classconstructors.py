class Student:
    college = "Anurag University"
    name = "Rama"
    id = 1011
    def introduce(self):
        print(f"{self.college} {self.name} {self.id}")
s = Student()
s.introduce()


""" class : A class is a blueprint for creating objects. It defines a set of attributes and methods that the created objects will have.
it has constructors to initialize the object properties.Attributes are the variables that hold data related to the object, while methods are functions that define the behavior of the object.
object : An object is an instance of a class. It is created based on the blueprint provided by the class. Each object can have its own unique values for the attributes defined in the class.
constructor : A constructor is a special method in a class that is automatically called when an object of the class is created. It is used to initialize the attributes of the object.
It will be implemented by default whenever object is created (implementedd only once)

Types of variables
1. instance variables : Instance variables are defined within the constructor using the self keyword. They are unique to each object and hold data specific to that object.
2. class variables : Class variables are defined within the class but outside any methods. They are
shared among all instances of the class.
3. local variables : Local variables are defined within a method and are only accessible within that method. They are used to hold temporary data needed for the method's execution.

eg : for constructor 
class Studnet:
def __init__(self):
    print("Obect is created")
s1 = Student()
"""
class Student:
    college = "Anurag University"
    def __init__(self, name, id):
        self.name = name
        self.id = id    
    def introduce(self):
        print(f"{self.college} {self.name} {self.id}")
s1 = Student("Rama", 1011)
s2 = Student("Sita", 1012)
print(s1.college, s1.name, s1.id)
s2.introduce()


