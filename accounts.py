class InsufficientFundsError(Exception):
    pass

class Account:
    def __init__(self, owner, balance=0):
        if not owner:
            raise ValueError("Owner cannot be empty")
        if balance < 0:
            raise ValueError("Balance cannot be less than 0")
        self.owner = owner
        self._balance = balance
        

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Must be an amount greater than zero")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Must be an amount greater than zero")
        if amount > self.balance:
            raise InsufficientFundsError("Not enough funds")
        self._balance -= amount

    @property
    def balance(self):
        return self._balance

    def __str__(self):
        return f"{self.owner}: £{self.balance:.2f}"


def main():
    acc = Account("Tom", 500)

    print("Choose a function:\n1. Deposit\n2. Withdraw")
    choice = int(input())

    if choice == 1:
        amount = int(input("Enter the amount to deposit: "))
        acc.deposit(amount)
    elif choice == 2:
        amount = int(input("Enter the amount to withdraw: "))
        acc.withdraw(amount)

    print(acc)

if __name__ == "__main__":
    main()