  #Assignment 1: Design Your Own Class! 🏗️

# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery  # in %

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def charge(self, amount):
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        print(f"{self.brand} {self.model} is now {self.battery}% charged 🔋")

    def __str__(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage, Battery: {self.battery}%"

# Child class (Inheritance)
class SmartWatch(Smartphone):
    def __init__(self, brand, model, battery, waterproof=True):
        # smartwatch has smaller storage, so fixed to 8GB
        super().__init__(brand, model, 8, battery)
        self.waterproof = waterproof

    def track_steps(self, steps):
        print(f"{self.brand} {self.model} tracked {steps} steps today 👟")

    def __str__(self):
        return f"{self.brand} {self.model} SmartWatch (Waterproof: {self.waterproof}) - Battery: {self.battery}%"
    

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S24", 256, 80)
watch1 = SmartWatch("Apple", "Watch 9", 60)

print(phone1)
phone1.make_call("0912345678")
phone1.charge(15)

print(watch1)
watch1.track_steps(5000)
watch1.charge(30)
