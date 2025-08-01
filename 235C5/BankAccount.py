class BankAccount:
    def __init__(self, bal=0):
        self.balance = bal
    def deposit(self, amt): self.balance += amt
    def withdraw(self, amt):
        if amt <= self.balance:
            self.balance -= amt
    def show(self): print("Balance:", self.balance)

acc = BankAccount()
acc.deposit(500)
acc.withdraw(200)
acc.show()
