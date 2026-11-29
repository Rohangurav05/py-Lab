class Bank:
    def __init__(self, name, acc_no):
        self.name=name
        self.acc_no=acc_no
        self.__total_balance=0

    def greet(self):
        print("Welcome ",self.name)

    def pin(self):
        new_pin=int(input("Enter the new pin :"))

        pin=int(input("Enter you the Pin: "))
        if pin==new_pin:
            
            while True:
                choice=int(input("Enter your choice : "))
                if choice==1:
                    b1.deposite()
                elif choice==2:
                    b1.withdraw()
                elif choice==3:
                    print("Thank You")
                    return
                else:
                    print("enter 1 for deposite")
                    print("enter 2 for withdraw")
                    print("enter 3 for Exit")

        else:
            print("You enter wrong pin")        
            
            

    def deposite(self):
        depo=int(input("Enter The amount for deposite : "))
        try:
            if depo<1:
                raise ValueError("Invalid amount")

            self.__total_balance=self.__total_balance+depo
            print("Your total balance is : ",self.__total_balance)

        except ValueError as e:
            print("Error",e)

    def withdraw(self):
        wdr=int(input("Enter the amount to withdraw: "))
        if wdr<1 or wdr > self.__total_balance:
            raise ValueError("Invalid Amount")

        self.__total_balance = self.__total_balance-wdr
        print("The total balance is :",self.__total_balance)

b1=Bank("Rohan",1001)

b1.greet()
b1.pin()
# b1.deposite()
# b1.withdraw()
