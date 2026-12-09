punctuation_marks = {' ', '.', ',', '!', '?', '-'}

text_a = input("Введіть фрагмент тексту для множини A: ")
set_a = set(text_a).difference(punctuation_marks)
text_b = input("Введіть фрагмент тексту для множини B: ")
set_b = set(text_b).difference(punctuation_marks)
text_c = input("Введіть фрагмент тексту для множини C: ")
set_c = set(text_c).difference(punctuation_marks)

left_set = set_a.union(set_b).symmetric_difference(set_c)
symmetric_ac = set_a.symmetric_difference(set_c)
right_set = symmetric_ac.difference(set_b).union(set_b.difference(set_c))

print("\nA =", "".join(sorted(set_a)))
print("B =", "".join(sorted(set_b)))
print("C =", "".join(sorted(set_c)))
print("\n(A ∪ B) Δ C         =", "".join(sorted(left_set)))
print("((A Δ C) \\ B) ∪ (B \\ C) =", "".join(sorted(right_set)))

if left_set == right_set:
    print("\nМножини рівні: ліва та права частини збігаються")
else:
    print("\nМножини не рівні")