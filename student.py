
class Student:
    def __init__(self, first_name, last_name,age, department):
        self.first_name = first_name 
        self.last_name = last_name 
        self.age = age 
        self.department = department 

    def get_fullName(self):
        print(f"Full Name = {self.first_name} {self.last_name}")
        
student1 = Student(first_name ="Adebayo", last_name = "Sumaila", age = "15yrs", department = "Agricultural_Engineering")

print(f"{student1.first_name} {student1.last_name}, age = {student1.age}")
print("")
student1.get_fullName()





