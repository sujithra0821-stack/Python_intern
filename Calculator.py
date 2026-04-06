a=float(input("enter a number:"))
b=float(input("enter a number:"))
op=input("enter the operator(+,-,*,/,%):")
if op=="+":
    print("result:",a+b)
elif op=="-":
    print("result:",a-b)
elif op=="*":
    print("result:",a*b)
elif op=="/":
    print("result:",a/b)
elif op=="%":
    print("result:",a%b)
else:
    print("invalid operator")