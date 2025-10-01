# --- customer.py ---


class Customer:
    def __init__(self, name, username, password, account):
        self.name = name
        self.username = username
        self.password = password
        self.account = account
    def show_info(self):
        print("--- Customer Info ---")
        print("Name:", self.name)
        print("Account Number:", self.account.account_number)
        self.account.show_balance()
