class Account: 
    def _init_(self,owner,balance=0):
        self.Owner = owner
        # Encapsulation: making balance private
        self.__balance = balance

        def deposit(self,amount):
            if amount > 0:
                self.__balance += amount
                print(f"You have deposited ${amount}, remaining balance: {self.__balanc}")
            else:
                print(f"You have not deposited ${amount}. Remaining balance: {self.__balance}")
def withdraw(self,amount):
    if 0 < amount <= self.__balance:
        self.balance -= amount
        print(f"You have withdrawn ${amount}. Remaining balance: {self.__balance}")
    else:
        print('Invalid amount or insufficent fund')

def get_balance(self):
    return self.__balance
