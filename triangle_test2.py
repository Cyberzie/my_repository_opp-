"""
class Rectangle:
    colour = "red" #creating an attribute inside a class
    def __init__(self, length, breadth):
        self.length = length 
        self.breadth = breadth
        self.colour = ""
obj1 = Rectangle(length = 30, breadth= 60)

print(obj1.length)

"""

class Vehicle:
    running = False 
    def __init__(self, owner) -> None: 
        self.owner = owner 

    def is_running(self):
        if self.running: 
            print(f"It is running")
        else:
            print(f"It is not running")

v1 = Vehicle(owner = "Adeiza Sumaila")
print(v1.owner)



