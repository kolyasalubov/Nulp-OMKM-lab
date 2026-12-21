import math
print('Enter a,b,c')
a = float(input('Enter a: '))
b = float(input('Enter b: '))
c = float(input('Enter c: '))
 
p_parametr = 0 - c
discriminant = a * a - 4 * b
 
if discriminant < 0:
    print('x ∈ (-inf; %.1f)' % p_parametr)
else:
    if discriminant == 0:
        x0 = a / 2
        if x0 > p_parametr:
            print('x ∈ (-inf; %.1f) U {%.1f}' % (p_parametr, x0))
            
        else:
            print('x ∈ (-inf; %.1f)' % p_parametr)
    else:
        x1 = (a - math.sqrt(discriminant)) / 2
        x2 = (a + math.sqrt(discriminant)) / 2
        if p_parametr < x1:
            print('x ∈ (-inf; %.1f) U [%.1f; %.1f]' % (p_parametr, x1, x2))
        elif p_parametr == x1:
            print('x ∈ (-inf; %.1f) U (%.1f; %.1f]' % (x1, x1, x2))
        elif p_parametr < x2:
            print('x ∈ (-inf; %.1f] U (%.1f; %.1f]' % (x1, p_parametr, x2))
        elif p_parametr == x2:
            print('x ∈ (-inf; %.1f]' % x1)
        else:
            print('x ∈ (-inf; %.1f] U [%.1f; %.1f)' % (x1, x2, p_parametr))