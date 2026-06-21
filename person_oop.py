"""
Based on your understanding of OOP in python so far;
write a programe to collect data from 5 people. The programe should include; 

1. A method to display each person's details e.g.: 
Full name: Esther Ade..., Age: 14, category: underage 

2. A method that displays only the person's age

Note: After collecting these details from the persons as stated above, 
Display the details for all of them 
Underage: <18
"""


class Person:
    def __init__(self, full_name, age):
        self.full_name = full_name  
        self.age = age 

    def get_details(self):
        if self.age > 18:
            self.category = "Adult"
        else: 
            self.category = "Underage"  
       
        print(f"Full name: {self.full_name}")
        print(f"Age: {self.age}")
        print(f"Category: {self.category}")

    def get_age(self):
        print(f"Age = {self.age}")

number_of_people = 2

persons = []

for i in range(number_of_people): 
    full_name = input("Enter your Fullname: ")
    age = int(input("Enter your age: "))

    person = Person(full_name, age)

    #add person to the list 
    persons.append(person)

for person in persons:
    print("-------------------")
    
for i in range(len(persons)):
    print(f"------------- Person {i+1} ------------")
    person = persons[i]
    person.get_details()
