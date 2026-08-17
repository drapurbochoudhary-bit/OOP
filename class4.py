# ==========================================

# POLYMORPHISM IN PYTHON

# ==========================================



# Polymorphism means:

# "One function (same method name), but many forms (different behaviors)."

# Every animal can "make_sound()",
# but each animal makes a different sound.


class Animal:
    # initialize the properties
    def __init__(self, name, age, eating_habit):
        self.name = name
        self.age = age
        self.eating_habit = eating_habit
    
    # actions
    def eat(self, food):
        print(f"{self.name} is eating a {food}")
    
    
    
    # another action
    def make_sound(self):
        print("Making Sound")     # this will be overridden in the child classes, so we don't need to write anything here.
    






# Child class
class Horse(Animal):
    # initialize the props
    def __init__(self, name, age, eating_habit):
        super().__init__(name, age, eating_habit)
    
    
    # action
    def run(self):
        print("The horse is running...")
    
    
    
    # making make_sound() function though it already exists in the parent class, 
    # but we are overriding it here.
    def make_sound(self):
        print("The horse is neighing...")





# Another child class
class Dog(Animal):
    # initialize the props
    def __init__(self, name, age, eating_habit):
        super().__init__(name, age, eating_habit)
    
    
    
    # action
    def make_sound(self):
        print("The dog is barking...")











# making real objects
horse = Horse("Badshah", 2, "herbivore")
dog = Dog("Tommy", 1, "omnivore")


# calling actions
horse.make_sound()
dog.make_sound()


# Explanation: this `make_sound()` method is present in the parent class,
# but we have overridden it in the child classes. 
# So, when we call `make_sound()` on the horse object,
# it will call the function defined in the Horse class, 
# and when we call it on the dog object, 
# it will call the function defined in the Dog class. 
# <--- This is polymorphism in action.

