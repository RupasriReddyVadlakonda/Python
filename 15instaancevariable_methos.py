""" Instance variable: this variable will store the values of instance this values are different to each object"""

# class variable: this variable will store the values of class this values are same to all objects
# local variable: this variable will store the values of method this values are different to each method
# instance variable example program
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


