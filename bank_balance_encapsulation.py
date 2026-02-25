class BankAccount:
    def __init__(self,owner,balance):
        self.owner=owner
        self.__balance= balance
    def deposit(self,amount):
        self.__balance+=amount
    def withdraw(self,amount):
        if amount<=self.__balance:
            self.__balance-=amount
        else:
            print("Isufficient balance")
    def get_balance(self):
        return self.__balance

acc = BankAccount("Usopp",250)
acc.deposit(300)
acc.withdraw(50)
print(acc.get_balance())  