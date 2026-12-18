P = {' ', '.', ',', '!', '?', '-'}

str1 = input('Введіть фрагмент тексту для множини A\n')
A = set(str1).difference(P)
str2 = input('Введіть фрагмент тексту для множини B\n')
B = set(str2).difference(P)
str3 = input('Введіть фрагмент тексту для множини C\n')
C = set(str3).difference(P)

LeftSet = A.intersection(B.symmetric_difference(C))
RightSet = A.intersection(B).symmetric_difference(A.intersection(C))

print('A ∩ (B Δ C) = ', LeftSet)
print('(A ∩ B) Δ (A ∩ C) = ', RightSet)

if LeftSet == RightSet:
    print(LeftSet, ' = ', RightSet)