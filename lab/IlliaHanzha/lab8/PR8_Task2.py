import math

x_m = float(input("Введіть число: "))
x_p = float(input("Введіть число: "))
x_q = float(input("Введіть число: "))

def create_list(x):
    result = []
    for k in range(1, 16):
        formula = math.sin(x**3) + 3*x*math.sin(k)
        result.append(formula)
    return result

def create_sum(arr):
    res = (max(arr) + min (arr))/2
    return res


M = create_list(x_m)
P = create_list(x_p)
Q = create_list(x_q)

print("M:", [f"{el:.2f}" for el in M])
print("P:", [f"{el:.2f}" for el in P])
print("Q:", [f"{el:.2f}" for el in Q])

print(f"Середнє M: {create_sum(M):.2f}")
print(f"Середнє P: {create_sum(P):.2f}")         
print(f"Середнє Q: {create_sum(Q):.2f}")         

