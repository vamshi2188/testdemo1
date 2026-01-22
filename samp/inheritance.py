# Base class
class Region:
    def __init__(self, name, population, area):
        self.name = name
        self.population = population  # in millions
        self.area = area              # in sq km
    
    def describe(self):
        return f"{self.name} has {self.population} million people."
    
    def density(self):
        return self.population * 1_000_000 / self.area

# Derived / child class
class State(Region):
    def __init__(self, name, population, area, capital):
        super().__init__(name, population, area)  # inherit from Region
        self.capital = capital
    
    def describe(self):
        return f"{self.name} (Capital: {self.capital}) has {self.population} million people."
    
    def famous_food(self):
        foods = {
            "Telangana": "Hyderabadi Biryani",
            "Punjab": "Makki di Roti & Sarson da Saag",
            "Kerala": "Appam & Stew"
        }
        return foods.get(self.name, "Varied cuisine")

# Derived /child class
class UnionTerritory(Region):
    def __init__(self, name, population, area, administrator):
        super().__init__(name, population, area)  # inherit from Region
        self.administrator = administrator
    
    def describe(self):
        return f"{self.name} is a Union Territory administered by {self.administrator}."


# State object
telangana = State("Karnataka", 35, 112077, "Hyderabad")
print(telangana.describe())          # Telangana (Capital: Hyderabad) has 35 million people.
print(f"Density: {telangana.density():.2f} per sq km")
print(telangana.famous_food())       # Hyderabadi Biryani

# Union Territory object
delhi = UnionTerritory("Delhi", 19, 1484, "Lieutenant Governor")
print(delhi.describe())              # Delhi is a Union Territory administered by Lieutenant Governor.
print(f"Density: {delhi.density():.2f} per sq km")
