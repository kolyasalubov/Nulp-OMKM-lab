import random

N = 17

P = []
for i in range(N):
    P.append(float(input(f"P[{i + 1}] = ")))

Q = []
for i in range(N):
    Q.append(round(random.uniform(-5, 5), 2))

neg_sum = 0.0
neg_count = 0
for x in Q:
    if x < 0:
        neg_sum += x
        neg_count += 1
avg_neg = neg_sum / neg_count if neg_count > 0 else 0.0

S = []
for i in range(N):
    S.append(round(P[i] + avg_neg, 2))


def show(name, arr):
    mx = max(arr)
    mn = min(arr)
    print(f"{name} = {arr}")
    print(f"max = {mx}, min = {mn}")
    if mn == 0:
        print("Відношення max/min не визначене (min = 0)")
    else:
        print(f"max/min = {mx / mn:.4f}")


print(f"Середнє арифметичне від'ємних елементів Q: {avg_neg:.4f}")
show("P", P)
show("Q", Q)
show("S", S)