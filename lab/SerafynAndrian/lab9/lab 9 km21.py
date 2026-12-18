class IntSet:
    def __init__(self, items=None):
        self.__items = set()
        if items:
            for x in items:
                self.__items.add(int(x))

    def __mul__(self, other):
        return IntSet(self.__items & other.__items)

    def __add__(self, other):
        return IntSet(self.__items | other.__items)

    def __sub__(self, other):
        return IntSet(self.__items - other.__items)

    def __iadd__(self, value):
        self.__items.add(int(value))
        return self

    def __isub__(self, value):
        self.__items.discard(int(value))
        return self

    def __str__(self):
        return '{' + ', '.join(str(x) for x in sorted(self.__items)) + '}'


def read_set(name):
    line = input(f'Введіть елементи множини {name} через пробіл: ')
    return IntSet(line.split())


a = read_set('A')
b = read_set('B')

while True:
    print(f'A = {a}, B = {b}')
    print('Оберіть дію:\n',
          '1 - A * B (переріз)\n',
          '2 - A + B (об\'єднання)\n',
          '3 - A - B (різниця)\n',
          '4 - A += x (додати число в A)\n',
          '5 - A -= x (видалити число з A)\n',
          '6 - завершити\n')
    choice = int(input())
    if choice == 6:
        break
    if choice == 1:
        print(f'A * B = {a * b}')
    elif choice == 2:
        print(f'A + B = {a + b}')
    elif choice == 3:
        print(f'A - B = {a - b}')
    elif choice == 4:
        x = int(input('Введіть ціле число: '))
        a += x
    elif choice == 5:
        x = int(input('Введіть ціле число: '))
        a -= x