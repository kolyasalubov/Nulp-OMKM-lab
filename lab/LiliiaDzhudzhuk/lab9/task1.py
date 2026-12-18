import math


class RationalNumber:
    """Клас для представлення раціонального числа (звичайного дробу)."""
    def __init__(self, numerator: int, denominator: int) -> None:
        """Ініціалізує дріб та скорочує його. Забороняє нульовий знаменник."""
        if denominator == 0:
            print('Знаменник не може дорівнювати 0.')
            exit()
        else:
            self.numerator = numerator
            self.denominator = denominator
            self.reduce()

    def reduce(self) -> None:
        """
        Скорочує дріб на найбільший спільний дільник 
        і переносить знак у чисельник.
        """
        divisor = math.gcd(self.numerator, self.denominator)
        self.numerator //= divisor
        self.denominator //= divisor
        if self.denominator < 0:
            self.numerator = -self.numerator
            self.denominator = -self.denominator

    def __str__(self) -> str:
        """Повертає текстове представлення дробу."""
        if self.denominator == 1 or self.numerator == 0:
            return f'{self.numerator}'
        return f'{self.numerator}/{self.denominator}'

    def __sub__(self, other: 'RationalNumber') -> 'RationalNumber':
        """Повертає різницю двох раціональних чисел (оператор '-')."""
        new_numerator = (self.numerator * other.denominator 
                        - other.numerator * self.denominator)
        new_denominator = self.denominator * other.denominator
        return RationalNumber(new_numerator, new_denominator)

    def __truediv__(self, other: 'RationalNumber') -> 'RationalNumber | None':
        """
        Повертає частку двох дробів (оператор '/') 
        або None при діленні на нуль.
        """
        if other.numerator == 0:
            return None
        else:
            new_numerator = self.numerator * other.denominator
            new_denominator = self.denominator * other.numerator
            return RationalNumber(new_numerator, new_denominator)

    def __pow__(self, power: int) -> 'RationalNumber | None':
        """Підносить дріб до цілого степеня (оператор '**')."""
        if power >= 0:
            new_numerator = self.numerator ** power
            new_denominator = self.denominator ** power
        else:
            if self.numerator == 0:
                return None
            new_numerator = self.denominator ** -power
            new_denominator = self.numerator ** -power
        return RationalNumber(new_numerator, new_denominator)
    
    def decrement(self) -> 'RationalNumber':
        """Зменшує дріб на одиницю (декремент)."""
        self.numerator -= self.denominator
        self.reduce()
        return self
    
    def __iadd__(self, other: 'RationalNumber') -> 'RationalNumber':
        """
        Додає інший дріб до поточного зі 
        збереженням результату (оператор '+=').
        """
        new_numerator = (self.numerator * other.denominator 
                        + other.numerator * self.denominator)
        new_denominator = self.denominator * other.denominator
        self.numerator = new_numerator
        self.denominator = new_denominator
        self.reduce()
        return self

numerator_fraction1 = int(input('Введіть чисельник першого дробу: '))
denominator_fraction1 = int(input('Введіть знаменник першого дробу: '))
numerator_fraction2 = int(input('Введіть чисельник другого дробу: '))
denominator_fraction2 = int(input('Введіть знаменник другого дробу: '))

fraction1 = RationalNumber(numerator_fraction1, denominator_fraction1)
fraction2 = RationalNumber(numerator_fraction2, denominator_fraction2)

while True:
    print(f'\nДріб 1 = {fraction1}, дріб 2 = {fraction2}.')
    print('1 - віднімання')
    print('2 - ділення')
    print('3 - піднесення до степеня')
    print('4 - декремент')
    print('5 - присвоєння з додаванням')
    print('6 - завершити')

    choice = int(input('Оберіть дію для перевірки: '))
    while choice not in (1, 2, 3, 4, 5, 6):
        print('Помилка. Введіть число від 1 до 6.')
        choice = int(input('Оберіть дію для перевірки: '))

    if choice == 6:
        break
    elif choice == 1:
        print(f'Результат: {fraction1 - fraction2}.')
    elif choice == 2:
        result = fraction1 / fraction2
        if result is None:
            print('Помилка. Ділити на нуль не можна.')
        else:
            print(f'Результат: {result}.')
    elif choice == 3:
        power = int(input('Введіть степінь, до якого піднести дроби: '))
        print(f'Дріб 1 у степені {power}: {fraction1 ** power}.')
        print(f'Дріб 2 у степені {power}: {fraction2 ** power}.')
    elif choice == 4:
        print(f'Декремент: {fraction1.decrement()}, {fraction2.decrement()}.')
    elif choice == 5:
        fraction1 += fraction2
        print(f'Оновлений дріб 1: {fraction1}.')