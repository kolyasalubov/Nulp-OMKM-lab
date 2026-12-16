P = {' ', ',', '.', '!', '?', '-',}

str1 = input ("Введіть фрагмент тексту для множини A\n")
A = set(str1).difference(P)

str2 = input ("Введіть фрагмент тексту для множини B\n")
B = set(str2).difference(P)

str3 = input ("Введіть фрагмент тексту для множини C\n")
C = set(str3).difference(P)

Left_set = A.difference(B).difference(C)
Right_set = (A|B)-(B|C)

print(rf"A\B\C: {Left_set}")
print(rf"(A|B)\(B|C): {Right_set}")

if Left_set == Right_set:
    print(f"Множини рівні: {Left_set} дорівнює {Right_set}")
else:
    print(f"Множини не рівні: {Left_set} не дорівнює {Right_set}")