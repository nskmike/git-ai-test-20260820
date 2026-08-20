import math

from shapes.circle import Circle
from shapes.square import Square
from shapes.triangle import Triangle


def main():
    c = Circle(5)
    assert math.isclose(c.area(), 78.53981633974483, rel_tol=1e-9)
    assert math.isclose(c.perimeter(), 31.41592653589793, rel_tol=1e-9)

    s = Square(4)
    assert s.area() == 16
    assert s.perimeter() == 16

    t = Triangle(6, 3)
    assert t.area() == 9.0

    print("All tests passed!")


if __name__ == "__main__":
    main()
