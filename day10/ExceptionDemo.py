

try:
    a = int(input("Enter  number1:"))
    b = int(input("Enter  number2:"))
    c = a/b
    
except ValueError as e:
    print("Invalid value!",e)
except ZeroDivisionError as e:
    print("Division by zero exception.",e)
else:
    print("result:",c)

#sample data
#d1:20,d2=ten