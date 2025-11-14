from bank_accounts import *
Marie =BankAccount(1000, "Marie")

Momo =BankAccount(2000, "Momo")

Marie.getBalance()
Momo.getBalance()

Marie.deposit(500000)
Marie.withdraw(109)


Marie.transfer(1000, Momo)


jim = InterestRewardsAccount(1000, "jim")
jim.getBalance()
jim.deposit(100)
jim.transfer(100, Marie)


Greenwood = SavingsAccount(1000, "Greenwood")
Greenwood.getBalance()
Greenwood.deposit(150)
Greenwood.transfer(300, Momo)
