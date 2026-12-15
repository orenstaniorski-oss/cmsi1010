from dataclasses import dataclass

@dataclass
class BankAccount1:
    owner : str
    balance : float = 0
    def __post_init__(self):
        if not (0 < self.balance <= 1000000):
            raise ValueError()
    def deposit(self, n):
        try:
            self.balance += n
            print(f"Deposited ${n:.2f}")
            print(f"You have ${self.balance:.2f}")
        except TypeError:
            print("deposit must be a number")
    def withdraw(self, n):
        if (self.balance - n) < 0:
            raise ValueError("Not enough money in account")
        try:
            self.balance -= n
            print(f"Withdrew ${n:.2f}")
            print(f"You have ${self.balance:.2f}")
        except TypeError:
            print("deposit must be a number")
    def __str__(self):
        return f"{self.owner}'s bank account has ${self.balance:.2f}"

class BankAccount2:
    def __init__(self, owner, balance=0):
        if not isinstance(owner, str) or owner.strip() == "":
            raise ValueError("Owner must be a non-empty string.")
        if not isinstance(balance, (int, float)):
            raise TypeError("Initial balance must be a number.")
        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Deposit amount must be a number.")
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.balance += amount

    def withdraw(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Withdrawal amount must be a number.")
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount

    def __str__(self):
        return f"{self.owner}'s account balance: ${self.balance:.2f}"



x = BankAccount1("Oren", 100)
x.withdraw(100.23435)
