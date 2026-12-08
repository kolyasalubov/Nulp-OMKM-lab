P = {' ', '.', ',', '!', '?', '-', ':', ';'}

str1 = input('Введіть фрагмент тексту для множини A: ')
str2 = input('Введіть фрагмент тексту для множини B: ')
str3 = input('Введіть фрагмент тексту для множини C: ')

A = set(str1).difference(P)
B = set(str2).difference(P)
C = set(str3).difference(P)

print('\nМножина A:', A)
print('Множина B:', B)
print('Множина C:', C)

LeftSet = (A.union(B)).symmetric_difference(C.difference(A))

RightSet = (A.union(C)).symmetric_difference(B.difference(A))

print('\nЛіва частина (A ∪ B) Δ (C \\ A) =', LeftSet)
print('Права частина (A ∪ C) Δ (B \\ A) =', RightSet)

if LeftSet == RightSet:
    print('\nРівність виконується: LeftSet == RightSet')
else:
    print('\nРівність не виконується')
