import random


def get_matrix_size():
    while True:
        try:
            raw_value = input("введите размер квадратной матрицы M (целое число от 1 до 50): ").strip()
            size = int(raw_value)
            if size <= 0:
                print("ошибка: размер матрицы должен быть положительным числом больше нуля.")
                continue
            if size > 50:
                print("ошибка: слишком большой размер, введите число не больше 50.")
                continue
            return size
        except ValueError:
            print("ошибка: нужно ввести одно целое число без букв и лишних символов.")


def generate_matrix(size):
    return [[random.randint(-100, 100) for _ in range(size)] for _ in range(size)]


def print_matrix(matrix):
    print("\nсгенерированная матрица:")
    for row in matrix:
        print(" ".join(f"{num:4d}" for num in row))


def find_saddle_points(matrix):
    size = len(matrix)
    row_mins = [min(row) for row in matrix]
    col_maxs = [max(matrix[r][c] for r in range(size)) for c in range(size)]

    saddle_points = []
    for r in range(size):
        for c in range(size):
            val = matrix[r][c]
            if val == row_mins[r] and val == col_maxs[c]:
                saddle_points.append((r, c, val))
    return saddle_points


def main():
    size = get_matrix_size()
    matrix = generate_matrix(size)
    print_matrix(matrix)

    points = find_saddle_points(matrix)
    print()
    if points:
        print("найденные седловые точки (индексы указаны с 0):")
        for r, c, val in points:
            print(f"строка: {r}, столбец: {c}, значение: {val}")
    else:
        print("в данной матрице седловых точек нет.")


if __name__ == "__main__":
    main()
