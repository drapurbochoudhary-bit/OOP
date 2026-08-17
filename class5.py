# Topic: Abstraction
# --- hiding the complexity/complex parts


# Difference between Abstraction and Encapsulation

# Encapsulation: 
# - Protect data by hiding it 
# - use private variables (example: __balance)

# Abstraction: 
# - Hiding the complexity of the system and showing only the essential features




# Real life example of Abstraction:

# - hiding the heating_water system from the customer in a coffee shop/machine
# ATM machine
# You insert the card
# Enter the pin
# Withdraw money

# You don't see
# - how the ATM machine connects to the bank server
# - how the ATM machine counts the money
# <----- these are complex parts you don't need to know: Abstraction






class CoffeeMachine:
    # initialize the properties
    def __init__(self, water, milk, coffee_powder):
        self.water = water
        self.milk = milk
        self.coffee_powder = coffee_powder
    
    
    # some actions
    # Private function: we dont want to show the heating process to the customer
    # - abstraction
    def __heat_water(self):
        print("Heating the water...")
    
    
    def make_coffee(self):
        # make the coffee
        # step 1: heat the water
        self.__heat_water()
        # step 2: mix the ingredients
        print("Mixing the ingredients...")
        # step 3: serve the coffee
        print("Serving the coffee...")







machine = CoffeeMachine(100, 50, 20)

# machine.__heat_water()  -- we cannot call it, it is hidden

machine.make_coffee()








