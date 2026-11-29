def read_students():
    students = {}
    print("вводите имя студента, затем его навыки по одному на строке.")
    print("пустая строка завершает ввод навыков текущего студента.")
    print("ввод '!!!' вместо имени студента завершает программу.\n")

    while True:
        try:
            name = input("введите имя студента (или '!!!' для завершения): ").strip()
            if name == "!!!":
                break
            if not name:
                raise ValueError("пустое имя")
            if name in students:
                print(f"ошибка: студент '{name}' уже был добавлен ранее. введите другое имя.")
                continue

            skills = set()
            while True:
                skill = input(f"  навык для {name} (Enter — закончить): ").strip()
                if skill == "!!!":
                    raise ValueError("символ завершения внутри списка навыков")
                if not skill:
                    break
                skills.add(skill)

            students[name] = skills
        except ValueError as err:
            if "символ завершения" in str(err):
                print("ошибка: '!!!' нужно вводить вместо имени студента. текущий ввод отменён.")
            else:
                print("ошибка: имя студента не может быть пустым.")

    return students


def find_identical_skills(students):
    names = sorted(students.keys())
    identical_groups = []
    visited = set()

    for i in range(len(names)):
        if names[i] in visited:
            continue
        group = [names[i]]
        for j in range(i + 1, len(names)):
            if students[names[i]] == students[names[j]]:
                group.append(names[j])
                visited.add(names[j])
        if len(group) > 1:
            identical_groups.append(group)

    return identical_groups


def find_strict_supersets(students):
    names = sorted(students.keys())
    supersets = []

    for p1 in names:
        for p2 in names:
            if p1 != p2 and students[p1].issuperset(students[p2]) and students[p1] != students[p2]:
                supersets.append(p1)
                break

    return supersets


def find_max_skills_students(students):
    max_count = max(len(skills) for skills in students.values())
    top_students = [name for name, skills in students.items() if len(skills) == max_count]
    return sorted(top_students), max_count


def print_jaccard_matrix(students):
    names = sorted(students.keys())
    col_width = max(max(len(name) for name in names), 6) + 2

    print("\nd. матрица сходства навыков (коэффициент Жаккарда):")
    header = " " * col_width + "".join(f"{name:>{col_width}}" for name in names)
    print(header)

    for p1 in names:
        row_str = f"{p1:<{col_width}}"
        for p2 in names:
            s1 = students[p1]
            s2 = students[p2]
            union_len = len(s1.union(s2))
            if union_len == 0:
                jaccard = 1.0
            else:
                jaccard = len(s1.intersection(s2)) / union_len
            row_str += f"{jaccard:>{col_width}.2f}"
        print(row_str)


def main():
    students = read_students()
    print()
    if not students:
        print("список студентов пуст, анализировать нечего.")
        return

    identical = find_identical_skills(students)
    print("a. студенты с полностью совпадающими наборами навыков:")
    if identical:
        for group in identical:
            print("  -", ", ".join(group))
    else:
        print("  таких студентов нет.")

    supersets = find_strict_supersets(students)
    print("\nb. студенты, чьё множество навыков — строгое надмножество для другого:")
    if supersets:
        print("  -", ", ".join(supersets))
    else:
        print("  таких студентов нет.")

    top_students, max_count = find_max_skills_students(students)
    print(f"\nc. студенты с самым большим количеством навыков ({max_count}):")
    print("  -", ", ".join(top_students))

    print_jaccard_matrix(students)


if __name__ == "__main__":
    main()
