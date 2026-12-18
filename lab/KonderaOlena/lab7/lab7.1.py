text_A = input("Введіть перший фрагмент тексту (для множини A): ")
text_B = input("Введіть другий фрагмент тексту (для множини B): ")
text_C = input("Введіть третій фрагмент тексту (для множини C): ")

set_A = set(text_A)
set_B = set(text_B)
set_C = set(text_C)

print("\nСформовані множини:")
print("A =", set_A)
print("B =", set_B)
print("C =", set_C)

left_side = set_A & (set_B ^ set_C)

right_side = (set_A - set_B) ^ (set_A - set_C)

print("\nРезультати обчислень:")
print("Ліва частина  A ∩ (B Δ C)        =", left_side)
print("Права частина (A \\ B) Δ (A \\ C) =", right_side)

if left_side == right_side:
    print("\nВисновок: Множини рівні (тотожність виконується).")
else:
    print("\nВисновок: Множини не рівні.")