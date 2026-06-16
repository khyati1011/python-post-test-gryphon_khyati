class bankaccount:
    __balance = 10000
    def deposit(self,):
        self.__balance += 10000
        print("Amount Deposited:", 10000)

    def withdraw(self, ):
        if 500 <= self.__balance:
            self.__balance -= 500
            print("Amount Withdrew:", 500)
        else:
            print("Insufficient funds")
    def get_balance(self):
        print(self.__balance)

b = bankaccount()
b.deposit()
b.withdraw()
b.get_balance()