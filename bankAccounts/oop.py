import json, os

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner}'s balance is now {self.balance}")

    def withdraw(self, amount):
        self.balance -= amount
        print(f"{self.owner}'s balance after withdrawal is now {self.balance}")

    def checkBalance(self):
        print(f"{self.owner}'s balance is {self.balance}")

    def save(self):
        fileName = "bankAccounts.json"
        if os.path.exists(fileName):
            with open(fileName, "r") as f:
                accounts = json.load(f)
        else:
            accounts = {}

        accounts[self.owner] = {"owner" : self.owner, "balance" : self.balance}

        data = {"owner": self.owner, "balance": self.balance}
        with open(fileName, "w") as f:
            json.dump(accounts, f, indent=4)

        print(f"Saved {self.owner}'s account")

    @classmethod
    def load(cls, owner):
        fileName = f"bankAccounts.json"
        if os.path.exists(fileName):
            with open(fileName, "r") as f:
                accounts = json.load(f)

            if owner in accounts:
                print(f"Loaded {owner}'s account.")
                data = accounts[owner]
                return cls(data["owner"], data["balance"])
            else:
                print(f"No account for {owner}")
                return cls(owner)
        else:
            print("No accounts file found, Creating new one.")
            return cls(owner)
a = BankAccount.load("Alex")
b = BankAccount.load("Benjamin")

a.checkBalance()
