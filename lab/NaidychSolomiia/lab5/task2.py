import random

array_b = []
array_c = []
array_a = [float(x) for x in input("Enter 10 numbers separated by spaces: ").split()]

while len(array_a) != 10:
    print("You must enter exactly 10 numbers!")
    array_a = [float(x) for x in input("Enter 10 numbers separated by spaces: ").split()]

for i in range(10):
    array_b.append(random.uniform(-4, 2))

average = sum(array_a) / 10

for x in array_b:
    if x < 0:
        array_c.append(average)
    else:
        array_c.append(x)

print("Array A:", array_a)
print("Array B:", array_b)
print("Array C:", array_c)
print("Average of A:", average)

closest_in_a = array_a[0]
for x in array_a:
    if abs(x - 1) < abs(closest_in_a - 1):
        closest_in_a = x

closest_in_b = array_b[0]
for x in array_b:
    if abs(x - 1) < abs(closest_in_b - 1):
        closest_in_b = x

closest_in_c = array_c[0]
for x in array_c:
    if abs(x - 1) < abs(closest_in_c - 1):
        closest_in_c = x

print("Element closest to 1 in array A:", closest_in_a)
print("Element closest to 1 in array B:", closest_in_b)
print("Element closest to 1 in array C:", closest_in_c)