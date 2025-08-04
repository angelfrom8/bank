class Bank:
    def __init__(self, balance, investments, holder_name, number_of_acc):
        self.balance = balance
        self.investments = investments
        self.location = ""
        self.holder_name = holder_name
        self.number_of_acc = number_of_acc
        self.holders={
            123445677890:"Kendrick",
            789654235374:"Lana",
            129743546525:"Dean",
        }
    def deposit(self, value):
        self.balance+= value
    def withdraw(self, value):
        self.balance-= value

user_num = int(input("What is your bank number? ")

bank1 = Bank(100, 50, "", user_num)

what_goes_in=int(input("How much would you like to deposit? "))
bank1.deposit(what_goes_in)
print(bank1.balance)

what_goes_out=int(input("How much would you like to withdraw? "))
bank1.withdraw(what_goes_out)
print(bank1.balance)

s