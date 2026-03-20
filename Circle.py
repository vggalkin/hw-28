#!/usr/bin/python3
# -*- coding: utf-8

import math

class Circle:
    def __init__(self, radius, color):
        self.radius = radius
        self.color = color

    def area(self):
        return math.pi * self.radius ** 2

    def circumference(self):
        return 2 * math.pi * self.radius

    def display_info(self):
        print(f"Окружность: радиус = {self.radius}, цвет = {self.color}")
        print(f"  Площадь: {self.area():.2f}")
        print(f"  Длина окружности: {self.circumference():.2f}")
        print()

circle1 = Circle(5, "красный")
circle2 = Circle(3, "синий")
circle3 = Circle(7.5, "зеленый")
circle4 = Circle(10, "желтый")

print("\nИспользование метода display_info():")
print("=" * 40)
circle1.display_info()
circle2.display_info()
circle3.display_info()
circle4.display_info()

