# Internship Task 10: Bank Account OOP Simulation

# ------------------- BANK ACCOUNT CLASS -------------------

class BankAccount:
    """Base class for bank accounts."""
    def __init__(self, account_number, account_holder, balance=0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.__balance = balance  # Encapsulated attribute

    # ---------------- METHODS ----------------
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{self.account_holder} deposited ${amount}. New balance: ${self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"{self.account_holder} withdrew ${amount}. New balance: ${self.__balance}")
            else:
                print("Insufficient balance!")
        else:
            print("Withdrawal amount must be positive.")

    def check_balance(self):
        print(f"{self.account_holder}'s balance: ${self.__balance}")

    # Encapsulation getter
    def get_balance(self):
        return self.__balance

# ------------------- SAVINGS ACCOUNT SUBCLASS -------------------

class SavingsAccount(BankAccount):
    """Savings account with interest."""
    def __init__(self, account_number, account_holder, balance=0, interest_rate=0.03):
        super().__init__(account_number, account_holder, balance)
        self.interest_rate = interest_rate

    # Method overriding
    def check_balance(self):
        print(f"Savings Account Balance for {self.account_holder}: ${self.get_balance():.2f}")

    def add_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)
        print(f"Interest of ${interest:.2f} added to {self.account_holder}'s account.")

# ------------------- CURRENT ACCOUNT SUBCLASS -------------------

class CurrentAccount(BankAccount):
    """Current account with overdraft."""
    def __init__(self, account_number, account_holder, balance=0, overdraft_limit=500):
        super().__init__(account_number, account_holder, balance)
        self.overdraft_limit = overdraft_limit

    # Overriding withdraw method
    def withdraw(self, amount):
        if amount <= self.get_balance() + self.overdraft_limit:
            new_balance = self.get_balance() - amount
            # Allow negative balance up to overdraft
            self._BankAccount__balance = new_balance
            print(f"{self.account_holder} withdrew ${amount}. New balance: ${self.get_balance():.2f}")
        else:
            print("Exceeded overdraft limit!")

# ------------------- SIMULATE BANK OPERATIONS -------------------

if __name__ == "__main__":
    print("Bank Account Simulation\n")

    # Create multiple objects
    acc1 = SavingsAccount("S1001", "Amit", 1000)
    acc2 = CurrentAccount("C1002", "Riya", 500)

    # Simulate operations
    acc1.check_balance()
    acc1.deposit(500)
    acc1.withdraw(200)
    acc1.add_interest()
    acc1.check_balance()

    print("\n---\n")

    acc2.check_balance()
    acc2.deposit(300)
    acc2.withdraw(900)  # Uses overdraft
    acc2.withdraw(200)  # Exceeds overdraft
    acc2.check_balance()