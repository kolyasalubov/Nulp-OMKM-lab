def nsd(n, k):
    d = n % k
    if d != 0:
        return nsd(k, d)
    else:
        return k

class fraction:
    def reduce(self):
        d = nsd(abs(self.__num__), self.__denom__)
        self.__num__ //= d
        self.__denom__ //= d

    def __init__(self, num, denom):
        if denom < 0:  
            num = -num
            denom = -denom
        self.__num__ = num
        self.__denom__ = denom
        if num != 0:
            self.reduce()
        else:
            self.__denom__ = 1

    def __mul__(self, other):
        a = self.__num__ * other.__num__
        b = self.__denom__ * other.__denom__
        return fraction(a, b)

    def __truediv__(self, other):
        a = self.__num__ * other.__denom__
        b = self.__denom__ * other.__num__
        return fraction(a, b)

    def __add__(self, n):
        a = self.__num__ + n * self.__denom__
        return fraction(a, self.__denom__)

    def __lt__(self, other):
        return self.__num__ * other.__denom__ < \
               other.__num__ * self.__denom__

    def __isub__(self, other):
        a = self.__num__ * other.__denom__ - \
            self.__denom__ * other.__num__
        b = self.__denom__ * other.__denom__
        result = fraction(a, b)
        self.__num__ = result.__num__
        self.__denom__ = result.__denom__
        return self

    def show(self):
        print('%d/%d' % (self.__num__, self.__denom__))

print('Enter first fraction x:')
n = int(input('numerator = '))
d = int(input('denominator = '))
x = fraction(n, d)

print('Enter second fraction y (numerator != 0):')
n = int(input('numerator = '))
d = int(input('denominator = '))
y = fraction(n, d)

k = int(input('Enter integer k = '))

print('x * y = ', end='')
(x * y).show()
print('x / y = ', end='')
(x / y).show()
print('x + k = ', end='')
(x + k).show()
if x < y:
    print('x < y')
else:
    print('x >= y')
x -= y
print('x -= y, x = ', end='')
x.show()
