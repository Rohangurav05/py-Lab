class Bank:
    def __init__(self, name, acc_no):
        self.name=name
        self.acc_no=acc_no
        total_balance=0

    def greet(self):
        print("Welcome ",self.name)

    def deposite(self):
        depo=int(input("Enter The amount for deposite : "))
        if depo<1:
            raise "Invalid amount"

        else:
            self.total_balance=total_balance+depo
            print("Your total balance is : ",total_balance)
    


b1=Bank("Rohan",1001)
b1.greet()
b1.deposite()

