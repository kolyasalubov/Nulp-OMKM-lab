import math
arraySize= 12

U = [float(input(f"U[{k}] = ")) for k in range(1, arraySize + 1)]
V = [11 * math.sin(math.sqrt((k + 3) ** 3)) for k in range(1, arraySize + 1)]

W = []
for u, v in zip(U, V):
    candidates = []
    if v != 0:
        candidates.append(u / v)
    if u != 0:
        candidates.append(v / u)
    W.append(max(candidates) if candidates else float("nan")) 

def sum_abs_less_than_1(arr):
    return sum(x for x in arr if abs(x) < 1) 

for name, arr in (("U", U), ("V", V), ("W", W)):
    print(f"\nArray {name}:")
    print([round(x, 4) for x in arr])
    print(f"Sum of elements with |x| < 1: {sum_abs_less_than_1(arr):.4f}")