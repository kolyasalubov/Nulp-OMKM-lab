set_a = set(input("Enter a text fragment for set A: ").replace(" ", ""))
set_b = set(input("Enter a text fragment for set B: ").replace(" ", ""))
set_c = set(input("Enter a text fragment for set C: ").replace(" ", ""))

print("Input sets: ")
print("A = ", sorted(set_a))
print("B = ", sorted(set_b))
print("C = ", sorted(set_c))

a_minus_b = set_a - set_b
b_sym_c = set_b ^ set_c
left = a_minus_b | b_sym_c

union_abc = set_a | set_b | set_c
b_and_c = set_b & set_c
right = union_abc - b_and_c

print("\nResults: ")
print("Left side = ", sorted(left))
print("Right side = ", sorted(right))

if left == right:
    print("\nThe sets are equal.")
else:
    print("\nThe sets are not equal.")
