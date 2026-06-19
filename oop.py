# attribute
# methods - behaviour 
"""
class Animal: 
    name = "goat"
    kindom = "Mammal"

animal_1 = Animal()

print(f"Animal Name is: {animal_1.name}")

animal_1.name = "cow"
print(f"Animal Name is: {animal_1.name}")
"""

#talking about methods 

class Car:
    # used to innitialize attributes used in the class 
    def __init__(self, name, brand, no_of_tyres):
        self.name = name 
        self.brand = brand 
        self.no_of_tyres = no_of_tyres

    def accelerate(self):
        print(f"{self.name} is Accelerating .......")

ferrari = Car(name ="Adeiza's Ferrari", brand = "Mobile_car", no_of_tyres = 4)
ferrari_2 = Car(name ="Samuel's Ferrari", brand = "Mobile_car", no_of_tyres = 8)

ferrari.accelerate()
ferrari_2.accelerate()


class Animal:

    #used to innitialize attributes used in the class 
    def __init__(self, name, colour, no_of_legs):
        self.name = name 
        self.colour = colour  
        self.no_of_legs = no_of_legs

    def running(self):
        print(f"{self.name} is running .......")

goat = Animal(name ="Pinokio", colour = "Black", no_of_legs = 4)
dog = Animal(name ="Bingo", colour = "White", no_of_legs = 4)

goat.running()
dog.running ()

#Inheritance 

class Dog(Animal):
    pass

my_dog = Dog(name = "Tig", colour = "Brown", no_of_legs = 4)
print(my_dog.no_of_legs)

