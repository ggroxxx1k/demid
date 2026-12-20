from functools import reduce


def get_average_grades(students):
    return dict(
        map(
            lambda item: (item[0], round(sum(item[1]) / len(item[1]), 2) if item[1] else 0.0),
            students.items(),
        )
    )


def get_total_grades_count(students):
    return reduce(lambda acc, grades: acc + len(grades), students.values(), 0)


students = {
    "иван": [5, 4, 5, 3],
    "мария": [5, 5, 5],
    "петр": [3, 4, 3, 2, 4],
    "анна": [4, 4, 5, 4],
}

try:
    if not students:
        raise ValueError("словарь студентов пуст")

    averages = get_average_grades(students)
    total_count = get_total_grades_count(students)

    print("средний балл каждого студента:")
    print(averages)
    print(f"всего оценок получила группа: {total_count}")
except (TypeError, ValueError, ZeroDivisionError) as err:
    print(f"ошибка при обработке данных: {err}")
