# Parent Class: Animal
class Animal:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        return "This animal moves in some way"
    
    def speak(self):
        return "This animal makes a sound"

# Child Classes with different move() implementations
class Dog(Animal):
    def move(self):
        return f"{self.name} runs enthusiastically! 🐕"
    
    def speak(self):
        return "Woof! Woof! 🐶"

class Fish(Animal):
    def move(self):
        return f"{self.name} swims gracefully through the water! 🐠"
    
    def speak(self):
        return "Blub blub... 🐟"

class Bird(Animal):
    def move(self):
        return f"{self.name} flies high in the sky! 🦅"
    
    def speak(self):
        return "Chirp chirp! 🐦"

class Snake(Animal):
    def move(self):
        return f"{self.name} slithers silently across the ground! 🐍"
    
    def speak(self):
        return "Hiss hiss... 🐍"

# Demonstration of polymorphism
def animal_parade(animals):
    print("=== ANIMAL PARADE ===")
    for animal in animals:
        print(animal.move())
        print(animal.speak())
        print()  # Empty line for spacing

# Creating different animal objects
buddy = Dog("Buddy")
nemo = Fish("Nemo")
tweety = Bird("Tweety")
nagini = Snake("Nagini")

# Putting them in a list and calling the same methods
zoo = [buddy, nemo, tweety, nagini]
animal_parade(zoo)

# Another demonstration - same method, different behaviors
print("=== INDIVIDUAL MOVEMENT ===")
print(buddy.move())    # Runs
print(nemo.move())     # Swims  
print(tweety.move())   # Flies
print(nagini.move())   # Slithers