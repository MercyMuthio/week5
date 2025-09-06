# Parent Class: Superhero
class Superhero:
    # Constructor to initialize each object with unique values
    def __init__(self, name, secret_identity, primary_power, energy_level=100):
        self.name = name  # Public attribute
        self._secret_identity = secret_identity  # Protected attribute
        self.primary_power = primary_power
        self.__energy_level = energy_level  # Private attribute (encapsulation!)
    
    # Public method to display hero info
    def introduce(self):
        return f"I am {self.name}, also known as {self._secret_identity}! My power is {self.primary_power}."
    
    # Encapsulation: Getter method for private energy level
    def get_energy_level(self):
        return f"Energy level: {self.__energy_level}%"
    
    # Encapsulation: Method to modify energy safely
    def use_power(self, energy_cost=10):
        if self.__energy_level >= energy_cost:
            self.__energy_level -= energy_cost
            return f"{self.name} uses {self.primary_power}! Energy decreased by {energy_cost}%."
        else:
            return "Not enough energy to use power! 💤"
    
    # Method that will be overridden in child classes (polymorphism preparation)
    def special_ability(self):
        return f"{self.name} performs a generic heroic action! 💥"

# Child Class: TechHero (inherits from Superhero)
class TechHero(Superhero):
    def __init__(self, name, secret_identity, primary_power, gadget, energy_level=100):
        # Call the parent class constructor
        super().__init__(name, secret_identity, primary_power, energy_level)
        self.gadget = gadget  # New attribute specific to TechHero
    
    # Overriding the parent's method (Polymorphism!)
    def special_ability(self):
        return f"{self.name} deploys {self.gadget} and hacks the mainframe! 🔧💻"
    
    # New method specific to TechHero
    def upgrade_gadget(self):
        return f"{self.gadget} has been upgraded to Mark II! ⚡"

# Creating objects
thor = Superhero("Thor", "Thor Odinson", "control of lightning", 150)
iron_man = TechHero("Iron Man", "Tony Stark", "powered armor suit", "J.A.R.V.I.S.", 200)

# Testing the classes
print("=== SUPERHERO INTRODUCTION ===")
print(thor.introduce())
print(iron_man.introduce())

print("\n=== ENERGY MANAGEMENT ===")
print(thor.get_energy_level())
print(iron_man.get_energy_level())

print("\n=== USING POWERS ===")
print(thor.use_power(20))
print(iron_man.use_power(15))

print("\n=== SPECIAL ABILITIES ===")
print(thor.special_ability())
print(iron_man.special_ability())  # Different implementation!

print("\n=== TECH HERO EXCLUSIVE ===")
print(iron_man.upgrade_gadget())