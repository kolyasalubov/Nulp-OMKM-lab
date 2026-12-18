import math

print("Введіть 15 елементів для масиву M:")
M = []
for i in range(15):
    val = float(input(f"M[{i+1}] = "))
    M.append(val)

T = []
for k in range(1, 16):
    tk = (99 * math.sin(k)) / ((k + 1) ** 2)
    T.append(tk)

min_M = min(M)

S = []
for val in T:
    if val < 0:
        S.append(min_M)
    else:
        S.append(val)

def count_greater_than_5(arr):
    count = 0
    for x in arr:
        if abs(x) > 5:
            count += 1
    return count

print("\n" + "="*40)
print("Масив M:", [round(x, 2) for x in M])
print("Масив T:", [round(x, 2) for x in T])
print("Масив S:", [round(x, 2) for x in S])
print("="*40)

print(f"Мінімальний елемент масиву M: {min_M:.2f}\n")

print(f"Кількість елементів з |x| > 5 у масиві M: {count_greater_than_5(M)}")
print(f"Кількість елементів з |x| > 5 у масиві T: {count_greater_than_5(T)}")
print(f"Кількість елементів з |x| > 5 у масиві S: {count_greater_than_5(S)}")