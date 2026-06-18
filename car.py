class Car:
    color = "Red"
    brand = "Lexus"
    max_speed = "200km/hr"

    def __init__(self, color, brand, max_speed, year):
        self.color = color 
        self.brand = brand 
        self.max_speed = max_speed
        self.year = year 
        
my_car1 = Car(color = "Red", brand = "Toyota", max_speed = "1800km/hr", year = 2010)
my_car2 = Car(color = "Purple", brand = "Lexus", max_speed = "2000km/hr", year = 2015)
my_car3 = Car(color = "Pink", brand = "Toyota", max_speed = "2500km/hr", year = 2013)


print(my_car1.color)
print(my_car1.brand)
print(my_car1.max_speed)
print(my_car1.year)
print("---------")
print(my_car2.color)
print(my_car2.brand)
print(my_car2.max_speed)
print(my_car2.year)
print("---------")
print(my_car3.color)
print(my_car3.brand)
print(my_car3.max_speed)
print(my_car3.year)


