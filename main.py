from account import Account
from customer import Customer
from authentication import Authentication
import random

class BankApp:
    def __init__(self):
        self.customers = []        # list to store registered customer
        self.auth = Authentication(self.customers)
        self.current_customer = None

    def register(self):
        print("=== Create New Account ===")
        name = input("Enter your name: ")
        account_number = str(random.randint(1000000000, 9999999999)) # this function is used to generate a random 10 digit numbers for new users.
        username = input("Choose a username: ")
        password = input("Choose a password: ")

         # Create account and customer
        account = Account(account_number, 0)                      # Starting with ₹0
        customer = Customer(name, username, password, account)

        # Add to customer list
        self.customers.append(customer)
        print("Account created successfully!")

    def login(self):
        print("=== Login ===")
        username = input("username:")
        password = input("passowrd: ")

        self.current_customer = self.auth.login(username, password)

        if self.current_customer:
            print("Login successful!")
            self.menu()
        else:
            print("Invalid username or password.")

    def menu(self):
        while True:
            print("--- Menu ---")
            print("1. Show Info")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Logout")

            choice = input("Enter choice: ")

            if choice == "1":
                self.current_customer.show_info()
            elif choice == "2":
                amount = float(input("Enter amount to deposit: \u20B9"))
                self.current_customer.account.deposit(amount)
            elif choice == "3":
                amount = float(input("Enter amount to withdraw: \u20B9"))
                self.current_customer.account.withdraw(amount)
            elif choice == "4":
                print("Logged out.")
                self.current_customer = None
                break
            else:
                print("Invalid choice. Try again.")

    def run(self):
        while True:
            print("== Welcome to the BICS Bank App ==")
            print("1. Register")
            print("2. Login")
            print("3. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.register()
            elif choice == "2":
                self.login()
            elif choice == "3":
                print("Thank you for using the BICS Bank App.")
                break
            else:
                print("Invalid choice. Try again.")

# Run the app
if __name__ == "__main__":
    app = BankApp()
   # app.run()
