balance=100000
choice=input("enter the whether u have to  credit/debit")
if (choice=="Debit"):
         amount=int(input("enter the amount to debit"))
         if(amount>balance):
              print("Insuffient balance ")
         else:
             print("Successfullu debited")
             balance -= amount
             print(f"Current balance is:{balance}")
elif (choice=="Credit"):
    amount = int(input("enter the amount to credit"))
    balance+=amount
    print("The amount is credited successfully")
    print(f"The Current balance{balance}")
else:
    print("Enter the correct choice")