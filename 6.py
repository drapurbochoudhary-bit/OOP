# Method (action/function) overriding


class Bird:
    # initialize properties
    def __init__(self, color, size):
        self.color = color
        self.size = size
    
    
    # some actions
    def eat(self):
        print("The bird is eating...")
    
    
    def fly(self):
        print("The bird is flying...")






class Penguin(Bird):
    # initialize props
    def __init__(self, color, size):
        super().__init__(color, size)
    
    
    # some actions
    def fly(self):
        print("The penguin cannot fly...")





# creating objects
magpie = Bird("black and white",  "small")

magpie.eat()
magpie.fly()


penguin = Penguin("black and white", "medium")
penguin.eat()
penguin.fly()











# Constructor and Destructor function

class Student:
    # initialize
    # Constructor function - it makes the actual object
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
    
    
    # action / normal function
    def study(self):
        print(f"{self.name} is studying...")
    
    
    
    # Destructor function - it destroys/delete the object
    def __del__(self):
        print("Student object is destroyed or deleted")




# making objects
student1 = Student("Zahin", 101)

student1.study()
