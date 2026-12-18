text_input_a = input("Enter the text for A: ")
text_input_b = input("Enter the text for B: ")
text_input_c = input("Enter the text for C: ")


set_a = set(text_input_a)
set_b = set(text_input_b)
set_c = set(text_input_c)


print("\nInitial sets:")
print("Set A:", set_a)
print("Set B:", set_b)
print("Set C:", set_c)


union_a_b = set_a | set_b
difference_b_c = set_b - set_c
left_side_result = union_a_b ^ difference_b_c

difference_a_b = set_a - set_b
intersection_b_c = set_b & set_c
right_side_result = difference_a_b | intersection_b_c


print("Calculation result:")
print("Left part  (A ∪ B) Δ (B \\ C):", left_side_result)
print("Right part (A \\ B) ∪ (B ∩ C):", right_side_result)



sets_are_equal = (left_side_result == right_side_result)

if sets_are_equal:
    print("\nThe equation is satisfied. The left and right parts are identical.")
else:
    print("\nThe equation is not satisfied! The left and right parts are not identical.")