def userInput():
   num1=int(input("Enter the first number:"))
   num2=int(input("Enter the second number:"))
   return num1,num2

def add(a=0,b=0):
    return a+b
def sub(a=0,b=0):
    return a-b
def div(a=0,b=0):
    return a/b
def mult(a=0,b=0):
    return a*b

print("welcome to cal")
while True:
    print("Select the choice\n 1:Add\n 2:Sub\n 3:Div\n 4:Mult\n 5:Stop")
    choice=int(input("Enter the choice:"))
    if(choice==1):
        x,y=userInput()
        print(f" Addition of two number:{add(x,y)}")

    elif (choice==2):
        x, y = userInput()
        print(f" Subtract of two number:{sub(x, y)}")

    elif (choice==3):
        x, y = userInput()
        print(f" Division of two number:{div(x, y)}")
    
    elif (choice==4):
        x, y = userInput()
        print(f" Division of two number:{mult(x, y)}")
    elif(choice==5):
        print("Stopped")
        break
    else:
        print ("enter the correct choice")

