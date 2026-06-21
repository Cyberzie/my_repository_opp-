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
        self.category = "category" 
         
    def get_details(self):
        if self.age > 18:
            self.category = "Adult"
        else:
            self.category = "Underage"
        print(f"Full Name: {self.full_name}")
        print(f"Age: {self.age}")
        print(f"Category: {self.category}")
    
    def get_age(self):
        print(f"\n{self.full_name}'s age is {self.age}years")


print(f"\n -- Enter details for the number of people --")
no_of_persons = int(input("Enter the number of people: "))

people = []

i = 0
while i < (no_of_persons): 
    print(f"\nEnter details for person {i+1}")
    full_name = input("Enter Full Name: ")
    age = int(input("Enter Age: "))
    person = Person(full_name, age)
    people.append(person)
    i = (i + 1)

print(f"\n--- All {no_of_persons} People Details ---")
for person in people:
    person.get_details()
    
print(f"\n--- All {no_of_persons} People Ages Only ---")
for person in people:
    person.get_age()




