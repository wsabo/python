class Account:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
    def __str__(self):
        return f"Balance: {self.balance}"

a1 = Account(200)
a2 = Account(50)

a1.transfer(a2, 100)

print(a1)  # 100
print(a2)  # 150