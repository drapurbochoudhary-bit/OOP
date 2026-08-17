

# Encapsulation: A capsule hides whats inside it and only exposes what people need to use

# Real life examples:

# 1. Bank Acc(ount
# - It has properties like owner name, balance
# - But you cannot directly access the balance   (you have to make function for checking balance)
# - The balance property is encapsulated



class BankAccount:
    
    # initialize the properties
    def __init__(self, owner_name, balance):
        self.owner_name = owner_name    # public property
        self.__balance = balance  # private property (encapsulated)
    
    
    
    def deposit(self, deposit_amount):
        self.__balance = self.__balance + deposit_amount
        print("You have deposited", deposit_amount)
    
    
    def withdraw(self, withdraw_amount):
        self.__balance = self.__balance - withdraw_amount
        print("You have withdrawn", withdraw_amount)
    
    
    def check_balance(self):
        print("Your balance is", self.__balance)




account1 = BankAccount("Omar Hasan", 80000)
account2 = BankAccount("Ubayda", 50000)
account3 = BankAccount("Zahin", 20000)


# show the properties
print(account1.owner_name)
# print(account1.__balance)  -- cannot access 


account1.check_balance()




