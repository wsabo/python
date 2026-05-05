class BankAccount:
    def __init__(self, owner, initial_balance=0):
        self.owner = owner
        self.__balance = initial_balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной.")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сумма снятия должна быть положительной.")
        if amount > self.__balance:
            raise ValueError("Недостаточно средств.")
        self.__balance -= amount

account = BankAccount("Иван", 1000)
account.deposit(500)
account.withdraw(200)
print(account.balance)  # 1300