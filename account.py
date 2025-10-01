# --- account.py ---
class Account:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"₹{amount} deposited. New Balance: ₹{self.balance}")  #HERE IT PRINTS THE BALANCE AFTER DEPOSITING THE AMOUNT

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"₹{amount} withdrawn. Remaining Balance: ₹{self.balance}") # IT SHOWS WITHDRAWL AMOUNT AND THE BALANCE AFTER WITHDRAWING THE AMOUNT
        else:
            print("Insufficient balance.")

    def show_balance(self):
        print(f"Current Balance: ₹{self.balance}")
