# Inheritance:
# - Inheriting some properties from previous generation


# Superclass: Parent class
# Subclass: Child class   (who inherits from parent class)



# Parent Class/ Super class
class Cat:
    # initialize the properties
    def __init__(self, name, age, color, eating_habit):
        self.name = name
        self.age = age
        self.color = color
        self.eating_habit = eating_habit
    
    
    
    # actions
    def eat(self, food):
        print(f"{self.name} is eating... It is {food}") 
    
    
    def sleep(self):
        print(f"{self.name} is sleeping...")
    
    
    def introduce(self):
        print(f"I am {self.name} and I am {self.eating_habit}")





# Child class/ Sub class
class Lion(Cat):
    # initialize the properties
    def __init__(self, name, age, color, eating_habit, roar_sound, size, weight):
        super().__init__(name, age, color, eating_habit)
        self.roar_sound = roar_sound
        self.size = size
        self.weight = weight
    
    
    
    def make_sound(self):
        print(f"The lion is roaring.. {self.roar_sound}")
    
    
    def run(self):
        print("The lion is running...")






# Another Child class/ Sub class

class Tiger(Cat):
    # initialize the properties
    def __init__(self, name, age, color, eating_habit, weight, speed):
        super().__init__(name, age, color, eating_habit)
        self.weight = weight
        self.speed = speed
    
    
    def run(self):
        print(f"The tiger is running at speed {self.speed} km/h")
    
    
    def hunt(self):
        print("The tiger is hunting...")









# Creating real animal objects

cat1 = Cat("Simba", 3, "Gray", "Carnivore")

cat1.introduce()
cat1.eat("fish")
cat1.sleep()




lion1 = Lion("Mufasa", 10, "Golden", "Carnivore", "Roarrrr", "Large", 180)

lion1.make_sound()
lion1.run()

lion1.eat("Deer")
lion1.sleep()
lion1.introduce()



tiger1 = Tiger("Sher Khan", 8, "Orange and black", "Carnivore", 200, 60)

tiger1.run()
tiger1.hunt()


tiger1.eat("Deer")
tiger1.sleep()
tiger1.introduce()
