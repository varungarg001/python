num1=int(input("Enter the num: "))
num2=int(input("Enter the num: "))

operation=input("Enter the operation +,*,/,%,//: ")

if(operation=='+'):
    print(num1+num2)
elif(operation=='-'):
    print(num1-num2)
elif(operation=='*'):
    print(num1*num2)
elif(operation=='/'):
    print(num1/num2)
elif(operation=='//'):
    print(num//num2)
elif(operation=='%'):
    print(num1%num2)
else:
    print("Wrong input")
