"""Тесты pytest для класса Rectangle."""

import pytest

from lab8_geometry import Rectangle


def test_area():
    rect = Rectangle(3, 4)
    assert rect.area == 12


def test_perimeter():
    rect = Rectangle(3, 4)
    assert rect.perimeter == 14


def test_setters_update_computed_properties():
    rect = Rectangle(1, 1)
    rect.width = 5
    rect.height = 2
    assert rect.area == 10
    assert rect.perimeter == 14


def test_negative_width_raises():
    with pytest.raises(ValueError):
        Rectangle(-1, 5)


def test_negative_height_raises():
    rect = Rectangle(2, 2)
    with pytest.raises(ValueError):
        rect.height = -3


def test_repr():
    assert repr(Rectangle(2, 3)) == "Rectangle(width=2, height=3)"
