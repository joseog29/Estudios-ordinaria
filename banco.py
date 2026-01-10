class Bank:
    def set_details(self, name):
        self.name = name
        self.balance = 0

    def display(self):
        if set_details is not None:
            return f'{self.name}, {self.balance}'
        
    def deposit(self, amount):
        if amount >= 0:
            self.balance = self.balance + amount
            return self.balance
        

 class BankAccount:
    def set_details(self, name, balance=0):
        self.name = name
        self.balance = balance
 
    def display(self):
         print(self.name, self.balance)
 
    def withdraw(self, amount):
        self.balance -= amount
 
    def deposit(self, amount):
        self.balance += amount       
    




        