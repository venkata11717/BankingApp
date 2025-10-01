# --- authentication.py ---
class Authentication:
    def __init__(self, customers):     # registered user 
        self.customers = customers     #  login checks

    def login(self, username, password):   #login method
        for customer in self.customers:
            if customer.username == username and customer.password == password:
                return customer
        return None
