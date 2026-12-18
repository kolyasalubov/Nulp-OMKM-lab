number = int(input("Enter a whole number: "))

if number > 0:
    result = sum(i**2 for i in range(number, 2 * number + 1))
    print(result)
else:
    print("The number must be greater than 0")
