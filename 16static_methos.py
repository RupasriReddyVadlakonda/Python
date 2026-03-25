# Static method: if a method do not have parameters as self and class and that method is not using any instance variables or class variables 
# Magic methods: add, init, str, comtain, len 
class Student:
    college = "Anurag University"
    def __init__(self, name, id):
        self.name = name
        self.id = id    
    def introduce(self):
        print(f"{self.college} {self.name} {self.id}")
    @staticmethod
    def info():
        print("This is a static method")
s1 = Student("Rama", 1011)
s2 = Student("Sita", 1012)
print(s1.college, s1.name, s1.id)
s2.introduce()
Student.info()

