import random
array = [round(random.uniform(-50.0, 50.0), 2) for number in range(25)]

print("Generated array:")
print(array)

M = float(input("\nEnter the number M: "))

sum_greater = 0.0
sum_less = 0.0

for x in array:
    if x > M:
        sum_greater += x
    elif x < M:
        sum_less += x

print(f"\nSum of elements greater than M({M}): {sum_greater:.2f}")
print(f"Sum of elements less than M ({M}): {sum_less:.2f}")

if sum_less != 0:
    ratio = sum_greater / sum_less
    print(f"Ratio: {ratio:.2f}")
else:
    print("Error: can't divide by zero")