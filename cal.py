a=int(input("enter  first number: "))
b=int(input("enter second number: "))
output=input("enter which operator you perform +/-/*//: ")
if output=='+':
    print("The Addition is:",a+b)
elif output=="-":
    print("The Subtraction is:",a-b)
elif output=="*":
    print("The Multiplication is:",a*b)
elif output=="/":
    print("The Division is:",a/b)
else:
    print("Invalid operator")                