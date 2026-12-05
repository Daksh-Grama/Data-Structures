"""Task: Create a secure bank account system.
Class Name: BankAccount
Attributes: account_holder, balance.
Methods:
deposit(amount): Adds money to the balance.
withdraw(amount): Subtracts money only if balance >= amount. If not, print "Insufficient Funds!".
check_balance(): Prints the current balance.
Logic Hint (Give if needed): Try to withdraw more money than you have to test the protection logic."""

class BankAccount:
    def __init__(self, account_holder: str, initial_balance: float = 0.0):
        self.account_holder = account_holder
        self.balance = max(0.0, float(initial_balance))

    def deposit(self, amount: float) -> None:
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif self.balance >= amount:
            self.balance -= amount
            print(f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")
        else:
            print("Insufficient Funds!")

    def check_balance(self) -> None:
        print(f"Account Holder: {self.account_holder} | Current Balance: ${self.balance:.2f}")


# --- Testing the protection logic ---
if __name__ == "__main__":
    account = BankAccount("Alex", 100.0)
    account.check_balance()

    account.deposit(50.0)
    account.withdraw(30.0)
    
    # Attempt to withdraw more than the available balance ($120.00)
    account.withdraw(200.0)
    
    account.check_balance()
