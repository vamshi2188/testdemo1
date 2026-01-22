class India:
    def __init__(self, name="India"):
        self.name = name
        self.states = []
    
    # Instance method to add a state
    def add_state(self, state_name):
        self.states.append(state_name)
        return f"{state_name} added to {self.name}"
    
    # Instance method to list states
    def list_states(self):
        return f"States in {self.name}: {', '.join(self.states)}"

    @staticmethod
    def info():
        return "India is the world's largest democracy."

country = India()
print(country)
print(dir(country))
country.add_state("Kerala")
country.add_state("Karnataka")
print(country.list_states())
print(country.info())