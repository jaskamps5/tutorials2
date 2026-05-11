import math

## calculator that perform operations like addition,subtraction,multiplication,and division of two given number

a = float(input("Enter a number "))
b = float(input("Enter a number "))
c = input("Choose an operation\n+ for Addition,\n- for Subtraction\n/ for Division\n* for Multiplication\n** for Exponent\n//\n\n")
c

if c == "+":
    print(a + b)
elif c == "-":
    print(a - b)
elif c == "/":
    print(a / b)
elif c == "*":
    print(a * b)
elif c == "**":
    print(a ** b)
elif c == "//":
    print(a // b)
else:
    print("ERROR!!!")






