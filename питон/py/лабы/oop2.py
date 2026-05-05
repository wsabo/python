class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount

    def __str__(self):
        return f"BankAccount of {self.owner}, Balance: ${self.__balance}"



acc = BankAccount("Alex", 100)

print(acc.balance)

acc.deposit(50)
acc.withdraw(30)

print(acc.balance)
print(acc)

try:
    account = BankAccount("John", 100)
    account.withdraw(150)  # This will raise an exception
except ValueError as e:
    print(f"Error: {e}")
