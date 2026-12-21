K_number = int(input("Enter value for K_number: "))
N_natural= int(input("Enter value for N_natural (N > K): "))

while N_natural <= K_number:
    print("N must be greater than K!")
    N_natural = int(input("Enter value for N (N > K): "))

print("%8s | %9s" % ("Number", "Square"))
for i in range(K_number, N_natural + 1):
    print("%8d | %9d" % (i, i ** 2))