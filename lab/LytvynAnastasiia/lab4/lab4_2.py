from math import cos

eps = 0.00001

print('Enter the value of variable x: ')
x = float(input())

# first term (k_term = 1): 2^1 * x^2 / 2! = x^2
k_term = 1
u_currTerm = x ** 2
s_sum = 0

while abs(u_currTerm) > eps:
    s_sum += u_currTerm
    # next term from the previous one:
    # u_currTerm(k+1) = -u_currTerm(k_term) * 4 * x^2 / ((2k_term + 1) * (2k_term + 2))
    u_currTerm *= -4 * x ** 2 / ((2 * k_term + 1) * (2 * k_term + 2))
    k_term += 1

result = 1 - s_sum
f = cos(x) ** 2

print('The amount of the series s_sum = %6.5f' % result)
print('The value of the function f = %6.5f' % f)
print('The number of terms : %2d' % (k_term - 1))