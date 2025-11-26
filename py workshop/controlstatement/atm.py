balance=100000
while True:
    type=input("Enter the type Credit/Debit/Stop:")
    if(type=="Stop"):
        break
    elif (type=="Debit"):
         amount=int(input("enter the amount to debit"))
         if(amount>balance):
              print("Insuffient balance ")
         else:
             print("Successfullu debited")
             balance -= amount
             print(f"Current balance is:{balance}")
    elif (type=="Credit"):
           amount = int(input("enter the amount to credit"))
           balance+=amount
           print("The amount is credited successfully")
           print(f"The Current balance{balance}")
    else:
           print("The correct choice")
