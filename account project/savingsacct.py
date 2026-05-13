from Account import Account

class Savings(Account):
    def __init__ (self, owner, balance=0, interest_rate=0.02):
        super().__init__(owner, balance)
        self.interest_rate = 0.02

        self.withdraw_limit = 100

def withdraw(self, amount):
        if amount > self.withdraw_limit:
             print(f"Withdraw failed: Amount exceeds the limit of ${self.withdraw_limit}")
        else:
             super().withdraw(amount)
             
             
        def apply_interest(self):
            interest = self.get_balance * self.interest_rate
            self.deposit(interest)
            print(f"Interest of ${interest} is applied. New balance: {self. get_balance()}")

            print("--- Saving Account---")
            savings = Savings( owner='Victor', balance=1000)
            print(f"Initial balance: {saving.get_balance()}")
            saving.apply_interest()
