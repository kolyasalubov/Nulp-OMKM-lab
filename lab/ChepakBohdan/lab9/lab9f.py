import math


class Rational:

  def __init__(self, num, den=1):
    if den == 0:
      raise ValueError("Знаменник не може дорівнювати нулю")
    if den < 0:
      num = -num
      den = -den
    d = math.gcd(abs(num), den)
    self._num = num // d
    self._den = den // d

  def get_num(self):
    return self._num

  def get_den(self):
    return self._den

  def set_num(self, val):
    temp = Rational(val, self._den)
    self._num = temp._num
    self._den = temp._den

  def set_den(self, val):
    temp = Rational(self._num, val)
    self._num = temp._num
    self._den = temp._den

  def __str__(self):
    if self._den == 1:
      return f"{self._num}"
    return f"{self._num}/{self._den}"

  def __mul__(self, other):
    return Rational(self._num * other._num, self._den * other._den)

  def __truediv__(self, other):
    if other._num == 0:
      raise ZeroDivisionError("Ділення на нуль неможливе")
    return Rational(self._num * other._den, self._den * other._num)

  def __add__(self, k):
    return Rational(self._num + k * self._den, self._den)

  def __lt__(self, other):
    return self._num * other._den < other._num * self._den

  def __isub__(self, other):
    new_num = self._num * other._den - other._num * self._den
    new_den = self._den * other._den
    temp = Rational(new_num, new_den)
    self._num = temp._num
    self._den = temp._den
    return self


def input_rational(name):
  while True:
    num = int(input(f"Введіть чисельник дробу {name}: "))
    den = int(input(f"Введіть знаменник дробу {name}: "))
    if den == 0:
      print("Знаменник не може дорівнювати нулю, спробуйте ще раз.")
    else:
      return Rational(num, den)


r1 = input_rational("r1")
r2 = input_rational("r2")

while True:
  print(f"\nЗараз: r1 = {r1}, r2 = {r2}")
  print("1 - множення (r1 * r2)")
  print("2 - ділення (r1 / r2)")
  print("3 - додавання цілого числа (r1 + k)")
  print("4 - порівняння менше (r1 < r2)")
  print("5 - віднімання з присвоєнням (r1 -= r2)")
  print("0 - вихід")

  choice = input("Оберіть дію: ")

  if choice == "1":
    print("Результат:", r1 * r2)
  elif choice == "2":
    if r2.get_num() == 0:
      print("На нуль ділити не можна.")
    else:
      print("Результат:", r1 / r2)
  elif choice == "3":
    k = int(input("Введіть ціле число k: "))
    print("Результат:", r1 + k)
  elif choice == "4":
    print("Результат r1 < r2:", r1 < r2)
  elif choice == "5":
    r1 -= r2
    print("Нове значення r1:", r1)
  elif choice == "0":
    break
  else:
    print("Невірний вибір.")
