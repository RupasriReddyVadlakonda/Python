# Encapsulation: Encapsulation is one of the fundamental principles of object-oriented programming (OOP). It refers to the bundling of data (attributes) and methods (functions) that operate on the data into a single unit, typically a class. Encapsulation also involves restricting direct access to some of an object's components, which can help prevent unintended interference and misuse of the data.
# In Python, encapsulation is achieved through the use of access modifiers. The most common access modifiers are:
# Public: Attributes and methods that are accessible from anywhere. They are defined without any leading underscores
# Protected: Attributes and methods that are intended to be accessed only within the class and its subclasses. They are defined with a single leading underscore (e.g., _protected_attribute).
# Private: Attributes and methods that are intended to be accessed only within the class. They are defined with a double leading underscore (e.g., __private_attribute). Python uses name mangling to make private attributes less accessible from outside the class.
class Student:
    def __init__(self, name, id):
        self.__name = name  # private attribute
        self.__id = id      # private attribute
    def introduce(self):
        print(f"Name: {self.__name}, ID: {self.__id}")
s1 = Student("Rama", 1011)
s2 = Student("Sita", 1012)
print(s1.introduce())
print(s2.introduce())
# print(s1.__name)  # This will raise an AttributeError because __name is a private attribute and cannot be accessed directly from outside the class.   
