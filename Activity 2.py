  #Activity 2: Polymorphism Challenge! 🎭

class Vehicle:
    def move(self):
        print("This vehicle is moving...")

class Car(Vehicle):
    def move(self):
        print("The car is driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("The plane is flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("The boat is sailing 🚤")

# Example usage
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
