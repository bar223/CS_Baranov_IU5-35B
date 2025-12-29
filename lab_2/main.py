# main.py

from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square
import emoji


def main():
    N = 2

    print("=" * 60)
    print(emoji.emojize(
        ":desktop_computer:  ТЕСТИРОВАНИЕ КЛАССОВ ГЕОМЕТРИЧЕСКИХ ФИГУР :desktop_computer:"))
    print("=" * 60)

    rect = Rectangle(N, N, "синий")
    circle = Circle(N, "зеленый")
    square = Square(N, "красный")

    print("\n" + emoji.emojize(":bar_chart: СОЗДАННЫЕ ФИГУРЫ:"))
    print(emoji.emojize(":blue_square: ") + str(rect))
    print(emoji.emojize(":green_circle: ") + str(circle))
    print(emoji.emojize(":red_square: ") + str(square))

    print("\n" + emoji.emojize(":sparkles: ДЕМОНСТРАЦИЯ ВНЕШНЕГО ПАКЕТА 'EMOJI':"))
    print(emoji.emojize(":chart_increasing: Растущий график"))
    print(emoji.emojize(":chart_decreasing: Спадающий график"))
    print(emoji.emojize(":bar_chart: Гистограмма"))

    print("\n" + emoji.emojize(":abacus: ВЫЧИСЛЕНИЕ ПЛОЩАДЕЙ:"))
    print(emoji.emojize(
        ":straight_ruler: Площадь прямоугольника: {:.2f}".format(rect.area())))
    print(emoji.emojize(
        ":red_circle: Площадь круга: {:.2f}".format(circle.area())))
    print(emoji.emojize(
        ":black_large_square: Площадь квадрата: {:.2f}".format(square.area())))

    print("\n" + emoji.emojize(":thumbs_up: ДОПОЛНИТЕЛЬНАЯ ИНФОРМАЦИЯ:"))
    print(emoji.emojize(":large_blue_diamond: Тип фигуры rect: {}").format(
        rect.FIGURE_TYPE))
    print(emoji.emojize(":large_blue_diamond: Тип фигуры circle: {}").format(
        circle.FIGURE_TYPE))
    print(emoji.emojize(":large_blue_diamond: Тип фигуры square: {}").format(
        square.FIGURE_TYPE))

    print("\n" + "=" * 60)
    print(emoji.emojize(":star: ЛАБОРАТОРНАЯ ВЫПОЛНЕНА УСПЕШНО! :star:"))
    print(emoji.emojize(":glowing_star: Использован пакет: emoji :glowing_star:"))
    print("=" * 60)


if __name__ == "__main__":
    main()
