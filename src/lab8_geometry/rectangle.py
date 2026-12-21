"""Средняя сложность, задание 9: класс с property.

Класс Rectangle использует property для контроля присваиваемых
значений: стороны не могут быть отрицательными, а площадь и
периметр вычисляются «на лету» через property только для чтения.
"""


class Rectangle:
    """Прямоугольник с валидацией сторон через property."""

    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    @property
    def width(self) -> float:
        return self._width

    @width.setter
    def width(self, value: float) -> None:
        if value < 0:
            raise ValueError("Ширина не может быть отрицательной")
        self._width = value

    @property
    def height(self) -> float:
        return self._height

    @height.setter
    def height(self, value: float) -> None:
        if value < 0:
            raise ValueError("Высота не может быть отрицательной")
        self._height = value

    @property
    def area(self) -> float:
        """Площадь (вычисляемое property, только чтение)."""
        return self._width * self._height

    @property
    def perimeter(self) -> float:
        """Периметр (вычисляемое property, только чтение)."""
        return 2 * (self._width + self._height)

    def __repr__(self) -> str:
        return f"Rectangle(width={self._width}, height={self._height})"
