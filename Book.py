#!/usr/bin/python3
# -*- coding: utf-8

class Book:
    def __init__(self, title, author, year):
        self._title = title
        self._author = author
        self._year = year

    def get_title(self):
        return self._title

    def get_author(self):
        return self._author

    def get_year(self):
        return self._year

    def set_title(self, title):
        self._title = title

    def set_author(self, author):
        self._author = author

    def set_year(self, year):
        if isinstance(year, int) and year > 0:
            self._year = year
        else:
            raise ValueError("Год издания должен быть положительным целым числом")

    def display_info(self):
        print(f"'{self._title}' - {self._author} ({self._year})")


book1 = Book("Война и мир", "Лев Толстой", 1869)
book2 = Book("Преступление и наказание", "Фёдор Достоевский", 1866)
book3 = Book("Мастер и Маргарита", "Михаил Булгаков", 1967)

print("=== Начальная информация о книгах ===")
book1.display_info()
book2.display_info()
book3.display_info()

print("\n=== Получение атрибутов через геттеры ===")
print(f"Книга 1: {book1.get_title()}, автор: {book1.get_author()}, год: {book1.get_year()}")
print(f"Книга 2: {book2.get_title()}, автор: {book2.get_author()}, год: {book2.get_year()}")
print(f"Книга 3: {book3.get_title()}, автор: {book3.get_author()}, год: {book3.get_year()}")

print("\n=== Изменение атрибутов через сеттеры ===")
book1.set_title("Война и мир (том 1)")
book1.set_year(1868)
book2.set_author("Ф.М. Достоевский")
book3.set_title("Мастер и Маргарита (нецензурная версия)")

print("\n=== Информация после изменений ===")
book1.display_info()
book2.display_info()
book3.display_info()

print("\n=== Дополнительная демонстрация ===")
book4 = Book("1984", "Джордж Оруэлл", 1949)
print(f"Новая книга: {book4.get_title()}, {book4.get_author()}, {book4.get_year()}")
book4.set_year(1948)
print(f"После изменения года: {book4.get_title()}, {book4.get_author()}, {book4.get_year()}")
