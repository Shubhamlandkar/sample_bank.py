class Bank_acc:
    def __init__(self,balance):
        self.__balance = balance


    def deposit(self,amount):
        if amount > 0 :
            self.__balance += amount

    def withdrawn(self,amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else: 
            print("there are is no balance")

    def get_balance(self):
        return self.__balance


acc = Bank_acc(1000)
acc.withdrawn(200) 
acc.deposit(300) 
acc.get_balance()
