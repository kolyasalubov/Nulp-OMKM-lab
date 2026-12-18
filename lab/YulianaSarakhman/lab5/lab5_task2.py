U = [float(x.strip()) for x in input("Enter 11 numbers separated by commas: ").split(",")]
if len(U) != 11:
    print(f"Attention! {len(U)} entered instead of 11!")
else:
    V = [((-1) ** k) * ((k + 2) * (k + 1)) ** 0.5 for k in range(1, 12)]
    W = [min(u, v) for u, v in zip(U, V)]

    print(f"U = {U}")
    print(f"V = {V}")
    print(f"W = {W}\n")


    def difference_max_avg(arr, name):
        avg = sum(arr) / len(arr)
        diff = max(arr) - avg
        print(f"Array {name}:")
        print(f"  Max element:     {max(arr):.4f}")
        print(f"  Arithmetic mean: {avg:.4f}")
        print(f"  Difference:      {diff:.4f}\n")


    difference_max_avg(U, "U")
    difference_max_avg(V, "V")
    difference_max_avg(W, "W")
