import math
def f(v, x):
  return v ** math.sin(x)

v = float(input('Enter value of v (v > 0): '))
while v <= 0:
  v = float(input('v must be greater than 0, please enter again: '))
p = float(input('Enter value of p: '))
q = float(input('Enter value of q: '))

y = (f(v, p) - f(v, q)) / (f(v, p) + f(v, q))

print('Value of the expression %4.3f' % y)
