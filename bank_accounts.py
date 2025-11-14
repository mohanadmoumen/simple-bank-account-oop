class BalanceExeption(Exception):
    pass

class BankAccount:
    def __init__(self,inialAmount ,account_name):
        self.balance = inialAmount
        self.name = account_name
        
        print(f"\nAccount'{self.name}' created.\nBalance = ${self.balance:.2f}")


    def getBalance(self):
        print(f"\nAccount '{self.name}' balance = ${self.balance:.2f}")


    def deposit(self, amount):
        self.balance = self.balance+amount
        print(f"\nDeposit successful.")
        self.getBalance()
        
    def viableTransaction(self, amount):
        if self.balance >= amount:
            return
        else:
            raise BalanceExeption(
                f"\nSorry, account '{self.name}' only has a balance of ${self.balance:.2f}"
                )
        
    def withdraw(self, amount):
        try:
            self.viableTransaction(amount)
            self.balance = self.balance - amount
            print("\nWithdraw complete.")
            self.getBalance()
        except BalanceExeption as error:
            print(f'\nWithdrw interrput: {error}')


    def transfer(self, amount, account):
        try:
            print('\n------------------\n\nBeginning' \
            'transfer.... 🚀')
            self.viableTransaction(amount)
            self.withdraw(amount)
            account.deposit(amount)
            print('transfer is complete!!!')
        except BalanceExeption as error:
            print(f'\nTransfer interrupted. X {error}')


class InterestRewardsAccount(BankAccount):
    def deposit(self, amount):
        self.balance = self.balance+(amount*1.05)
        print("\nDeposit cpmplete.")
        self.getBalance()


class SavingsAccount(InterestRewardsAccount):
    def __init__(self, inialAmount, account_name):
        super().__init__(inialAmount, account_name)
        self.fee = 5
    
    def withdraw(self, amount):
        try:
            self.viableTransaction(amount + self.fee)
            self.balance = self.balance - (amount + self.fee)
            print("\nWithdraw completed.")
            self.getBalance()
        except BalanceExeption as error:
            print(f'\nWithdraw interrupted: {error}')