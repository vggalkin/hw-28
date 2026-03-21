#!/usr/bin/python3
# -*- coding: utf-8

class Student:
    def __init__(self, name, age, grades=None):
        self.name = name
        self.age = age
        self.grades = grades if grades is not None else []

    def add_grade(self, grade):
        if 2 <= grade <= 5:
            self.grades.append(grade)
        else:
            print(f"Ошибка: Оценка {grade} должна быть от 2 до 5")

    def calculate_average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def get_status(self):
        avg_grade = self.calculate_average_grade()

        if avg_grade >= 4.5:
            return "отличник"
        elif avg_grade >= 3.5:
            return "хорошист"
        elif avg_grade >= 2.5:
            return "троечник"
        else:
            return "двоечник"

    def display_info(self):
        avg_grade = self.calculate_average_grade()
        status = self.get_status()

        print(f"\n{'=' * 40}")
        print(f"Студент: {self.name}")
        print(f"Возраст: {self.age} лет")
        print(f"Оценки: {self.grades}")
        print(f"Средний балл: {avg_grade:.2f}")
        print(f"Статус: {status}")
        print(f"{'=' * 40}")

student1 = Student("Анна Иванова", 20, [5, 5, 4, 5, 5])
student1.add_grade(5)  # Добавляем ещё одну пятёрку

student2 = Student("Петр Петров", 19, [4, 4, 5, 3, 4])

student3 = Student("Мария Сидорова", 21, [3, 3, 4, 3, 3])

student4 = Student("Иван Смирнов", 18)

student4.add_grade(4)
student4.add_grade(3)
student4.add_grade(5)

student5 = Student("Елена Козлова", 22, [5, 5, 5, 4, 5])
student5.add_grade(3)

print("Информация о студентах:")

students = [student1, student2, student3, student4, student5]

for i, student in enumerate(students, 1):
    print(f"\nСтудент {i}:")
    student.display_info()

    print(f"Средний балл (отдельный вызов): {student.calculate_average_grade():.2f}")
    print(f"Статус (отдельный вызов): {student.get_status()}")

print("\n" + "=" * 50)
print("Дополнительная демонстрация:")
print("=" * 50)

print("\nИзменение статуса студента при добавлении оценок:")
temp_student = Student("Тестовый студент", 20, [3, 3, 3])
temp_student.display_info()

print("\nДобавляем отличные оценки:")
temp_student.add_grade(5)
temp_student.add_grade(5)
temp_student.display_info()
