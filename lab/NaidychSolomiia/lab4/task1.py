element_count = int(input("Enter the number of elements: "))
while element_count <= 0:
    print("Value must be greater than zero!")
    element_count = int(input("Enter the number of elements: "))

elements = [3, 7]
for k in range(2, element_count):
    elements.append(2 * elements[k - 1] + 3 * elements[k - 2])
print("Sequence elements:", *elements[:element_count])