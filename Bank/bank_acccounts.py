class BalanceException(Exception):
  pass

class BankAccount:

  def __init__(self, initAmount, accName):
    self.balance = initAmount
    self.account_name = accName
    print('\nAccount Created!')
    print(f'\tAccount Name: {self.account_name}')
    print(f'\tAccount Balance: {self.balance:.2f}')

  def displayBalance(self):
    print(f'Account Name: {self.account_name} || Current Balance: {self.balance:.2f}\n')

  def depositMoney(self, amount):
    self.balance += amount
    print(f'\n{amount:.2f} Successfully Deposited! ||  Acccount Balance: {self.balance:.2f}')

  def validTransaction(self, amount):
    if(amount <= self.balance):
      return
    else:
      raise BalanceException(
        f'{self.account_name}, Your Account Has Insufficient Balance!'
      )

  def witdrawMoney(self, amount):
    try:
      self.validTransaction(amount)
      self.balance -= amount
      print()
      print('Withdraw Completed Successfully!')
      print('Your Account Balance: ')
      self.displayBalance()
    except BalanceException as error:
      print(f'\nWithdrawl Failed! {error}')

  def tranferMoney(self, amount, accName):
    try:
      self.validTransaction(amount)
      self.witdrawMoney(amount)
      print('-'*40)
      print(f'{amount} Withdrawn Successfully!')
      accName.depositMoney(amount)
      print()
      print('Transfer Completed Successfully!')
    except BalanceException as error:
      print(f'Transfer Failed! {error}')

class InterestRewardAccount(BankAccount):

  def depositMoney(self, amount):
    self.balance += (amount*1.05)
    print('\Deposit Complete')
    self.displayBalance()

class SavingsAccount(InterestRewardAccount):

  def __init__(self, initAmount, accName):
    super().__init__(initAmount, accName)
    self.fee = 5
  
  def witdrawMoney(self, amount):
    try:
      self.validTransaction(amount+self.fee)
      self.balance -= (amount + self.fee)
      print()
      print('Withdraw Completed Successfully!')
      self.displayBalance()
    except BalanceException as error:
      print(f'\nWithdrawl Failed, {error}')