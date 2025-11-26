balance=100000
amount=int(input("enter the amount to debit"))
if(amount>balance):
              print("Insuffient balance ")
else:
             print("Successfullu debited")
             balance -= amount
             print(f"Current balance is:{balance}")