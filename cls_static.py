class Student:
    
    @classmethod
    def from_string(cls, student_str):
        name, age, grade = student_str.split('-')
        return cls(name, int(age), grade)
    
    def __init__(self, name, age, grade):
        #instances variables
        self.name = name
        self.age = age
        self.grade = grade 

    def display_info(self):
        return f"Name: {self.name}, Age: {self.age}, Grade: {self.grade}"
    
    @staticmethod
    def is_adult(age):  
        return age >= 18
    
# Example usage of the class method and static method
print(Student.is_adult(20))  # True
    
student1 = Student.from_string("Alice-20-A")
print(student1.display_info())