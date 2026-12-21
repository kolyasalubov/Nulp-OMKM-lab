P = {' ', '.', ',', ';', ':', '!', '?', '-'}

str1 = input('Enter fragment of text for set A\n')
A = set(str1).difference(P)
str2 = input('Enter fragment of text for set B\n')
B = set(str2).difference(P)
str3 = input('Enter fragment of text for set C\n')
C = set(str3).difference(P)

print('A =', sorted(A))
print('B =', sorted(B))
print('C =', sorted(C))

LeftSet = A.union(B).symmetric_difference(C.difference(A))
RightSet = A.union(C).symmetric_difference(B.difference(A))

print('(A ∪ B) Δ (C \\ A) =', sorted(LeftSet))
print('(A ∪ C) Δ (B \\ A) =', sorted(RightSet))

if LeftSet == RightSet:
    print('Equality holds')
else:
    print('Equality does not hold')
    print('Difference of sets:', sorted(LeftSet.symmetric_difference(RightSet)))