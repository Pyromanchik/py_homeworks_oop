class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer) and
                course in lecturer.courses_attached and
                course in self.courses_in_progress and
                1 <= grade <= 10):

            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        avg_grade = self._calculate_avg_grade()
        courses_in_progress = ', '.join(self.courses_in_progress)
        finished_courses = ', '.join(self.finished_courses)

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_grade:.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")

    def _calculate_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_avg_grade() < other._calculate_avg_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_avg_grade() <= other._calculate_avg_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_avg_grade() == other._calculate_avg_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        avg_grade = self._calculate_avg_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_grade:.1f}")

    def _calculate_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_avg_grade() < other._calculate_avg_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_avg_grade() <= other._calculate_avg_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_avg_grade() == other._calculate_avg_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student) and
                course in self.courses_attached and
                course in student.courses_in_progress and
                1 <= grade <= 10):

            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'


# Функции для подсчета средних оценок
def calculate_avg_hw_grade(students, course):
    total_grades = []
    for student in students:
        if course in student.grades:
            total_grades.extend(student.grades[course])

    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)


def calculate_avg_lecture_grade(lecturers, course):
    total_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            total_grades.extend(lecturer.grades[course])

    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)


# ПОЛЕВЫЕ ИСПЫТАНИЯ
print("=== ПОЛЕВЫЕ ИСПЫТАНИЯ ===")

# Создаем по 2 экземпляра каждого класса
print("\n--- СОЗДАЕМ ОБЪЕКТЫ ---")

# Лекторы
lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Петр', 'Петров')

# Проверяющие
reviewer1 = Reviewer('Сергей', 'Сергеев')
reviewer2 = Reviewer('Анна', 'Андреева')

# Студенты
student1 = Student('Мария', 'Мариева', 'Ж')
student2 = Student('Алексей', 'Алексеев', 'М')

print("Объекты созданы успешно!")

# Настраиваем курсы
print("\n--- НАСТРАИВАЕМ КУРСЫ ---")

lecturer1.courses_attached += ['Python', 'Java', 'Git']
lecturer2.courses_attached += ['Python', 'C++', 'Django']

reviewer1.courses_attached += ['Python', 'Java']
reviewer2.courses_attached += ['C++', 'Django']

student1.courses_in_progress += ['Python', 'Java', 'Git']
student2.courses_in_progress += ['Python', 'C++', 'Django']

student1.finished_courses += ['Введение в программирование']
student2.finished_courses += ['Основы алгоритмов']

print("Курсы настроены!")

# Вызываем все созданные методы
print("\n--- ВЫЗЫВАЕМ МЕТОДЫ ---")

# Оценка лекции
print("Студенты оценивают лекции:")
print(student1.rate_lecture(lecturer1, 'Python', 9))
print(student1.rate_lecture(lecturer1, 'Python', 8))
print(student1.rate_lecture(lecturer1, 'Java', 10))
print(student1.rate_lecture(lecturer2, 'Python', 7))
print(student1.rate_lecture(lecturer2, 'C++', 6))  # Ошибка - студент не изучает C++

print(student2.rate_lecture(lecturer1, 'Python', 8))
print(student2.rate_lecture(lecturer2, 'Python', 9))
print(student2.rate_lecture(lecturer2, 'C++', 10))
print(student2.rate_lecture(lecturer2, 'Django', 8))

# Проверка домашнего задания
print("\nПроверяющие оценивают ДЗ:")
print(reviewer1.rate_hw(student1, 'Python', 9))
print(reviewer1.rate_hw(student1, 'Python', 10))
print(reviewer1.rate_hw(student1, 'Java', 8))
print(reviewer1.rate_hw(student2, 'Python', 7))  # Ошибка - reviewer1 не прикреплен к Python для student2

print(reviewer2.rate_hw(student2, 'C++', 9))
print(reviewer2.rate_hw(student2, 'C++', 8))
print(reviewer2.rate_hw(student2, 'Django', 10))
print(reviewer2.rate_hw(student1, 'Git', 7))  # Ошибка - reviewer2 не прикреплен к Git

# __str__
print("\n--- ТЕСТИРУЕМ __str__ ---")
print("Reviewer 1:")
print(reviewer1)
print("\nReviewer 2:")
print(reviewer2)

print("\nLecturer 1:")
print(lecturer1)
print("\nLecturer 2:")
print(lecturer2)

print("\nStudent 1:")
print(student1)
print("\nStudent 2:")
print(student2)

# Сравнение
print("\n--- ТЕСТИРУЕМ СРАВНЕНИЕ ---")
print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
print(f"lecturer1 < lecturer2: {lecturer1 < lecturer2}")
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")

print(f"student1 > student2: {student1 > student2}")
print(f"student1 < student2: {student1 < student2}")
print(f"student1 == student2: {student1 == student2}")

# Средние оценки
print("\n--- ТЕСТИРУЕМ ФУНКЦИИ ПОДСЧЕТА ---")

students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

courses_to_check = ['Python', 'Java', 'C++', 'Django', 'Git']

for course in courses_to_check:
    avg_hw = calculate_avg_hw_grade(students_list, course)
    avg_lecture = calculate_avg_lecture_grade(lecturers_list, course)

    print(f"\nКурс: {course}")
    print(f"Средняя оценка за ДЗ: {avg_hw:.1f}")
    print(f"Средняя оценка за лекции: {avg_lecture:.1f}")

# Все оценки
print("\n--- ВСЕ ОЦЕНКИ ДЛЯ ПРОВЕРКИ ---")
print(f"Оценки student1: {student1.grades}")
print(f"Оценки student2: {student2.grades}")
print(f"Оценки lecturer1: {lecturer1.grades}")
print(f"Оценки lecturer2: {lecturer2.grades}")