class BankAccount:
    def __init__(self, account_number, owner, balance = 0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    def display(self):
        print("Account Number:", self.account_number)
        print("Owner:", self.owner)
        print("Balance: Rs.", self.balance)


class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account):
        for a in self.accounts:
            if a.account_number == account.account_number:
                print("Account with number", account.account_number, "already exists.")
                return 
    
        self.accounts.append(account)
        print("Account added successfully.")
    
   
    def display(self):
        if not self.accounts:
            print("No accounts found.")
            return
        
        for account in self.accounts:
            account.display() 
            print()

    def search_account(self, account_number):
        for account in self.accounts:
            if account.account_number == account_number:
                return account 
            
        return None
    
    def update_account(self, account_number, owner = None, balance = None):
        account = self.search_account(account_number)
        if account is None:
            print("Account with number", account_number, "not found.")
            return 
        
        if owner is not None:
            account.owner = owner

        if balance is not None:
            if balance < 0: 
                print("Balance cannot be negative.")
                return 
            account.balance = balance 

        print("Account updated successfully.")

    def delete_account(self, account_number):
        account = self.search_account(account_number)
        if account is None:
            print("Account with number", account_number, "not found.")
            return 
        
        self.accounts.remove(account)
        print("Account deleted successfully.")


    
    def deposit(self, account_number, amount):
        account = self.search_account(account_number)
        if account is None:
            print("Account with number", account_number, "not found.")
            return
        
        if amount <= 0:
            print("Deposit amount must be greater than 0.")
            return

        account.balance += amount
        print("Deposit successful. New balance:", account.balance)


    def withdraw(self, account_number, amount):
        account = self.search_account(account_number)
        if account is None:
            print("Account with number", account_number, "not found.")
            return

        if amount <= 0:
            print("Withdrawal amount must be greater than 0.")
            return
        if account.balance < amount:
            print("Insufficient balance. Withdrawal failed.")
            return 

        account.balance -= amount
        print("Withdrawal successful. New balance:", account.balance)



    
    def transfer(self, from_account_number, to_account_number, amount):
     from_account = self.search_account(from_account_number)
     to_account = self.search_account(to_account_number)

     
     
     
     if from_account is None:
         print("From account with number", from_account_number, "not found.")
         return

     
     
     
     if from_account_number == to_account_number:
         print("Cannot transfer to the same account.")
         return

     
     
     
     if to_account is None:
         print("To account with number", to_account_number, "not found.")
         return

     
     
     
     if amount <= 0:
         print("Transfer amount must be greater than 0.")
         return

     
     
     
     if from_account.balance < amount:
        print("Insufficient balance in from account. Transfer failed.")
        return

     from_account.balance -= amount
     to_account.balance += amount

     print("Transfer successful.")
     print("New balance of from account:", from_account.balance)
     print("New balance of to account:", to_account.balance)

        
bank = Bank()


A1 = BankAccount(1001, "Alice", 5000)
A2 = BankAccount(1002, "Bob", 3000)
A3 = BankAccount(1003, "Charlie", 7000)


bank.add_account(A1)
bank.add_account(A2)
bank.add_account(A3)

bank.display()

bank.update_account(1002, owner = "Robert", balance = 4000)
bank.display()

bank.deposit(1002, 1000)
bank.display()

bank.search_account(1002).display()

bank.transfer(1002, 1003, 2000)

bank.search_account(1002).display()
bank.search_account(1003).display()