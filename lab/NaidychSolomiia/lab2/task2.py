import math 

a = float(input("Enter the value of a: "))
x = float(input("Enter the value of x: "))

try:
    if 1 <= x <= 2:
            y = a * x**8 * math.log(x)
            print("The function result is", y)

    elif x < 1:
        print("The function result is, 1")

    else:
        y = math.exp(a * x) * math.cos(a * x)
        print("The function result is", y)
except OverflowError: 
    print("Error, the result is too large!")
