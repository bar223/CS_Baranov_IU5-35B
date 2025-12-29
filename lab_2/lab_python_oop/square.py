# square.py
from lab_python_oop.rectangle import Rectangle


class Square(Rectangle):
    FIGURE_TYPE = "Квадрат"

    def __init__(self, side, color):
        super().__init__(side, side, color)
        self.side = side

    def __repr__(self):
        return ('{} {} цвета со стороной {:.2f} и площадью {:.2f}.'
                .format(self.FIGURE_TYPE,
                        self.color.color,
                        self.side,
                        self.area()))
