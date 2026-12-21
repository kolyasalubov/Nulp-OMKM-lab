import random
arraySize = 22
arr = [random.randint(-100, 100) for i in range(arraySize)]

# Enter a and b, repeating until b > a
while True:
    a = float(input("a = "))
    b = float(input("b = "))
    if b >a:
        break
    print("Error: b must be greater than a. Try again.")

total = sum(x for x in arr if x < a or x > b)

print("Array:", arr)
print(f"Segment: [{a}; {b}]")
print("Sum of elements outside the segment:", total)