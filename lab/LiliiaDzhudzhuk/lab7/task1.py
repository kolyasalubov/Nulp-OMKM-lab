text_set_a = set(input("Введіть фрагмент тексту для множини A: "))
text_set_b = set(input("Введіть фрагмент тексту для множини B: "))
text_set_c = set(input("Введіть фрагмент тексту для множини C: "))

ab_symmetric_difference =text_set_a ^ text_set_b
left_part = ab_symmetric_difference - text_set_c

ac_difference = text_set_a - text_set_c
bc_difference = text_set_b - text_set_c
right_part = ac_difference ^ bc_difference

print("Результат лівої частини:", left_part)
print("Результат правої частини:", right_part)

if left_part == right_part:
        print("Рівність виконується.")
else:
    print("Рівність не виконується.")