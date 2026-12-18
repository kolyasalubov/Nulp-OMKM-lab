import math

a = list(map(float, input("Введіть 10 чисел: ").split()))
if len(a) != 10:
    print("Error")
else:
    pos_sum_a = 0
    pos_count_a = 0
    
    pos_sum_b = 0
    pos_count_b = 0
    
    pos_sum_c = 0
    pos_count_c = 0

    b = []
    for k in range(1,11):
        b_k = (((-1) ** k) * (2 * (k ** 2) + 1)) / k    
        b.append(b_k)

    c = b.copy()
    for i in range(10):
        if b[i]<0:
            c[i] = a[i]

    for x in a:
        if x > 0:
            pos_count_a += 1
            pos_sum_a += x
    for x in b:
        if x > 0:
            pos_count_b += 1
            pos_sum_b += x
    for x in c:
        if x > 0:
            pos_sum_c += x
            pos_count_c +=1

    medium_a = pos_sum_a / pos_count_a if pos_count_a > 0 else None
    medium_b = pos_sum_b / pos_count_b if pos_count_b > 0 else None
    medium_c = pos_sum_c / pos_count_c if pos_count_c > 0 else None

    print("a:", [f"{x:.2f}" for x in a])
    print("b:", [f"{x:.2f}" for x in b])
    print("c:", [f"{x:.2f}" for x in c])

    print("Середнє додатних a:", f"{medium_a:.2f}" if medium_a is not None else "немає додатних елементів")
    print("Середнє додатних b:", f"{medium_b:.2f}" if medium_b is not None else "немає додатних елементів")
    print("Середнє додатних c:", f"{medium_c:.2f}" if medium_c is not None else "немає додатних елементів")
