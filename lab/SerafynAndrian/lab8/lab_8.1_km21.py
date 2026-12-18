import math


def read_float(prompt):
    return float(input(prompt))


def input_data():
    p = read_float("p = ")
    q = read_float("q = ")
    u = read_float("u = ")
    v = read_float("v = ")
    return p, q, u, v


def root(base, n):
    return base ** (1 / n)


def numerator(p, q, v):
    return root(abs(math.sin(p)), v) - root(abs(math.sin(q)), v)


def denominator(p, q, u):
    return root(abs(math.sin(q)), u) + root(abs(math.sin(p)), u)


def calc_t(p, q, u, v):
    return numerator(p, q, v) / denominator(p, q, u)


def output_result(num, den, t):
    print("Чисельник =", num)
    print("Знаменник =", den)
    print("t =", t)


def main():
    p, q, u, v = input_data()
    num = numerator(p, q, v)
    den = denominator(p, q, u)
    if den == 0:
        print("Ділення на нуль")
        return
    t = calc_t(p, q, u, v)
    output_result(num, den, t)


main()