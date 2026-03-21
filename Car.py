#!/usr/bin/python3
# -*- coding: utf-8

class Car:
    def __init__(self, brand, model, color, year):
        self.brand = brand
        self.model = model
        self.color = color
        self.year = year

    def get_brand(self):
        return self.brand

    def get_model(self):
        return self.model

    def get_color(self):
        return self.color

    def get_year(self):
        return self.year

    def set_brand(self, brand):
        self.brand = brand

    def set_model(self, model):
        self.model = model

    def set_color(self, color):
        self.color = color

    def set_year(self, year):
        if isinstance(year, int) and year > 1885:
            self.year = year
        else:
            print("Ошибка: год должен быть целым числом больше 1885")

    def display_info(self):
        print(f"Автомобиль: {self.brand} {self.model}, "
              f"{self.color} цвет, {self.year} год выпуска")


print("Создание объектов:")
car1 = Car("Toyota", "Camry", "Серебристый", 2020)
car2 = Car("BMW", "X5", "Черный", 2022)
car3 = Car("Tesla", "Model 3", "Красный", 2023)

print("\n" + "=" * 50)
print("Демонстрация работы методов:")

print("\n1. Toyota Camry:")
car1.display_info()
print(f"Марка: {car1.get_brand()}")
print(f"Модель: {car1.get_model()}")
print(f"Цвет: {car1.get_color()}")
print(f"Год выпуска: {car1.get_year()}")
car1.set_color("Синий")
print(f"Новый цвет: {car1.get_color()}")
car1.display_info()

print("\n2. BMW X5:")
car2.display_info()
car2.set_year(2023)
print(f"Обновленный год выпуска: {car2.get_year()}")
car2.display_info()

print("\n3. Tesla Model 3:")
car3.display_info()
car3.set_brand("Tesla Motors")
car3.set_model("Model Y")
print("После изменений:")
car3.display_info()

print("\n" + "=" * 50)
print("Список всех автомобилей:")

cars = [car1, car2, car3]
for i, car in enumerate(cars, 1):
    print(f"{i}. {car.get_brand()} {car.get_model()} - "
          f"{car.get_color()} цвет, {car.get_year()} год")
