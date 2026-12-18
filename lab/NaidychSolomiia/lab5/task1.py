target_value = float(input("Enter the target value: "))
number_list = [int(i) for i in input("Enter 19 values: ").split()]

while len(number_list) != 19:
    print("You must enter exactly 19 numbers!")
    number_list = [int(i) for i in input("Enter 19 values: ").split()]

sum_even = sum([i for i in number_list if i < target_value and i % 2 == 0])
sum_odd = sum([i for i in number_list if i > target_value and i % 2 == 1])

print("The sum of even numbers: ", sum_even)
print("The sum of odd numbers: ", sum_odd)