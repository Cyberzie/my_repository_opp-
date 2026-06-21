
class Rectangle:
    colour = "red" #creating an attribute inside a class
    def __init__(self, length, breadth):
        self.length = length 
        self.breadth = breadth
        

obj1 = Rectangle(length = 30, breadth= 60)
obj2 = Rectangle(length = 50, breadth= 20)

print(obj1.length)
print(obj1.colour)
print(obj2.length)
print(obj2.colour)

class Vehicle:
    running = False 
    def __init__(self, owner) -> None: 
        self.owner = owner 

    def is_running(self):
        if self.running: 
            print(f"It is running")
        else:
            print(f"It is not running")

v1 = Vehicle("Adeiza Sumaila")
print(v1.owner)



