# biquadratic.py
import sys
import math
from typing import NamedTuple


class SquareRootResult:
    NoRoots = NamedTuple("NoRoots", [])
    OneRoot = NamedTuple("OneRoot", [("root", float)])
    TwoRoots = NamedTuple("TwoRoots", [("root1", float), ("root2", float)])
    ThreeRoots = NamedTuple(
        "ThreeRoots", [("root1", float), ("root2", float), ("root3", float)])
    FourRoots = NamedTuple("FourRoots", [(
        "root1", float), ("root2", float), ("root3", float), ("root4", float)])


def get_coef(index, prompt):
    try:
        coef_str = sys.argv[index]
        coef = float(coef_str)
        return coef
    except (IndexError, ValueError):
        while True:
            print(prompt)
            try:
                coef_str = input()
                coef = float(coef_str)
                return coef
            except ValueError:
                print("Ошибка: введите число. Попробуйте еще раз.")


def get_roots_squared(a, b, c):
    if a == 0 and b == 0 and c == 0:
        print("Бесконечно много корней")
        exit()
    elif a == 0 and b == 0:
        print("Нет корней")
    D = b*b - 4*a*c
    if D == 0.0:
        root = -b / (2.0*a)
        return SquareRootResult.OneRoot(root)
    elif D > 0.0:
        sqD = math.sqrt(D)
        root1 = (-b + sqD) / (2.0*a)
        root2 = (-b - sqD) / (2.0*a)
        return SquareRootResult.TwoRoots(root1, root2)
    else:
        return SquareRootResult.NoRoots()


def get_roots(a, b, c):
    roots_tuple = get_roots_squared(a, b, c)
    roots = []
    match roots_tuple:
        case SquareRootResult.TwoRoots(root1, root2):
            for i in [root1, root2]:
                if i > 0:
                    roots += [math.sqrt(i), -math.sqrt(i)]
                elif i == 0:
                    roots += [0]
        case SquareRootResult.OneRoot(root):
            if root > 0:
                roots += [math.sqrt(root), -math.sqrt(root)]
            elif root == 0:
                roots += [0]
        case SquareRootResult.NoRoots():
            return SquareRootResult.NoRoots()

    if len(roots) == 4:
        return SquareRootResult.FourRoots(roots[0], roots[1], roots[2], roots[3])
    elif len(roots) == 3:
        return SquareRootResult.ThreeRoots(roots[0], roots[1], roots[2])
    elif len(roots) == 2:
        return SquareRootResult.TwoRoots(roots[0], roots[1])
    elif len(roots) == 1:
        return SquareRootResult.OneRoot(roots[0])
    else:
        return SquareRootResult.NoRoots()


def print_roots(roots_tuple):
    match roots_tuple:
        case SquareRootResult.FourRoots(root1, root2, root3, root4):
            print(f'Четыре корня: {root1}, {root2}, {root3}, {root4}')
        case SquareRootResult.ThreeRoots(root1, root2, root3):
            print(f'Три корня: {root1}, {root2}, {root3}')
        case SquareRootResult.TwoRoots(root1, root2):
            print(f'Два корня: {root1} и {root2}')
        case SquareRootResult.OneRoot(root):
            print(f'Один корень: {root}')
        case SquareRootResult.NoRoots():
            print('Нет корней')


def main():
    a = get_coef(1, 'Введите коэффициент А:')
    b = get_coef(2, 'Введите коэффициент B:')
    c = get_coef(3, 'Введите коэффициент C:')

    roots = get_roots(a, b, c)
    print_roots(roots)


if __name__ == "__main__":
    main()
