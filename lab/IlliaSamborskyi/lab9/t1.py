import math


class rational:
    def __init__(self, chisel, znam):
        divisor = math.gcd(chisel, znam)
        if znam < 0:
            divisor = -divisor
        self.chisel = chisel // divisor
        self.znam = znam // divisor

    def __sub__(self, other):
        return rational(self.chisel * other.znam - self.znam * other.chisel, self.znam * other.znam)

    def __add__(self, other):
        return rational(self.chisel * other.znam + self.znam * other.chisel, self.znam * other.znam)

    def __lt__(self, other):
        return self.chisel * other.znam < other.chisel * self.znam

    def __isub__(self, other):
        return self - other

    def __str__(self):
        return f'{self.chisel}/{self.znam}'


a = rational(int(input('Чисельник a: ')), int(input('Знаменник a: ')))
b = rational(int(input('Чисельник b: ')), int(input('Знаменник b: ')))
celi = int(input('Ціле число: '))

while True:
    print(f'a = {a},  b = {b}')
    choise = int(input('1 - a - b, 2 - a + ціле, 3 - a < b, 4 - a -= b, 5 - вихід: '))
    if choise == 5:
        break
    if choise == 1:
        print(f'{a} - {b} = {a - b}')
    if choise == 2:
        print(f'{a} + {celi} = {a + rational(celi, 1)}')
    if choise == 3:
        print(f'{a} < {b} : {a < b}')
    if choise == 4:
        a -= b
        print(f'Нове значення a = {a}')
