from abc import ABC, abstractmethod
class payment(ABC):
    @abstractmethod
    def pay(self):
        pass
    @abstractmethod
    def receipt(self):
        pass
class Gpay(payment):
    def pay(self):
        print("Payment done through Gpay")
    def receipt(self):
        print("Receipt generated through Gpay")
class creditcard(payment):
    def pay(self):
        print("Payment done through Credit Card")
    def receipt(self):
        print("Receipt generated through Credit Card")
        
g=Gpay()
g.pay()
g.receipt()

c = creditcard()
c.pay()
c.receipt()

