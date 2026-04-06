temp=float(input("enter the temperature:"))
unit=input("enter the unit (C or F):")
if unit=="C" or unit=="c":
    temp=temp*5/9+32
    print(f"The temperature in fahrenheit is:{temp:.2f}")   
elif unit=="F" or unit=="f":
    temp=(temp-32)*5/9
    print(f"The temperature in celcius is:{temp:.2f}")
else:
    print("Invalid unit")