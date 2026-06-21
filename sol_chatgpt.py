class Person:
    def __init__(self, full_name, age):
        self.full_name = full_name
        self.age = age

    # Method 1: Display full details
    def display_details(self):
        category = "Underage" if self.age < 18 else "Adult"
        print(f"Full name: {self.full_name}, Age: {self.age}, Category: {category}")

    # Method 2: Display only age
    def display_age(self):
        print(f"{self.full_name}'s Age: {self.age}")

# List to store all persons
people = []

# Collect number of persons
num = int(input("Enter number of persons: "))

for i in range(num):
    print(f"\nEnter details for person {i+1}")
    name = input("Full name: ")
    age = int(input("Age: "))
    
    person = Person(name, age)
    people.append(person)

# Display all details
print("\n--- All Persons Details ---")
for person in people:
    person.display_details()

# Display only ages
print("\n--- Ages Only ---")
for person in people:
    person.display_age()