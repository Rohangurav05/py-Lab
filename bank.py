class Bank:
    def __init__(self, name, acc_no):
        self.name=name
        self.acc_no=acc_no
        self.__total_balance=0

    def greet(self):
        print("Welcome ",self.name)

    def deposite(self):
        depo=int(input("Enter The amount for deposite : "))
        try:
            if depo<1:
                raise ValueError("Invalid amount")

            self.__total_balance=self.__total_balance+depo
            print("Your total balance is : ",self.__total_balance)

        except ValueError as e:
            print("Error",e)

    

b1=Bank("Rohan",1001)

b1.greet()
b1.deposite()

