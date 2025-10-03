from bank_acccounts import *

Ram = BankAccount(10000, 'Ram Prasad Majhi')
Hari = BankAccount(17000, 'Hari Prasad Majhi')

Hari.displayBalance()
BankAccount.depositMoney(Hari, 2000)

Ram.witdrawMoney(2000)
# Hari.witdrawMoney(25000)

Ram.tranferMoney(5000, Hari)
Hari.displayBalance()

Sujal = InterestRewardAccount(1000, 'Sujal Sahay')

Sujal.displayBalance()

Sujal.depositMoney(1500)

Sujal.tranferMoney(700, Ram)

Harish = SavingsAccount(2000, 'Harish Bali')

Harish.displayBalance()

Harish.depositMoney(100)

Harish.tranferMoney(300, Hari)