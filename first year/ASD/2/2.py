def read_friendships():
    friendships = {}
    print("вводите пары друзей в формате: Имя1 --- Имя2")
    print("для завершения ввода введите: !!!\n")

    while True:
        try:
            line = input("введите пару друзей: ").strip()
            if line == "!!!":
                break
            if not line:
                print("ошибка: пустая строка. введите имена или '!!!' для выхода.")
                continue

            parts = line.split("---")
            if len(parts) != 2:
                raise ValueError("неверный разделитель")

            person_1 = parts[0].strip()
            person_2 = parts[1].strip()

            if not person_1 or not person_2:
                raise ValueError("пустое имя")
            if person_1 == person_2:
                print("ошибка: человек не может дружить сам с собой.")
                continue

            friendships.setdefault(person_1, set()).add(person_2)
            friendships.setdefault(person_2, set()).add(person_1)
        except ValueError:
            print("ошибка формата: используйте строго шаблон 'Имя1 --- Имя2' (с тремя дефисами).")

    return friendships


def find_common_friends_pairs(friendships):
    people = sorted(friendships.keys())
    result_pairs = []

    for i in range(len(people)):
        for j in range(i + 1, len(people)):
            p1 = people[i]
            p2 = people[j]
            common = friendships[p1].intersection(friendships[p2])
            if len(common) >= 2:
                result_pairs.append((p1, p2, len(common)))

    return result_pairs


def main():
    friendships = read_friendships()
    print()
    if not friendships:
        print("данные о дружбе не были введены.")
        return

    pairs = find_common_friends_pairs(friendships)
    if pairs:
        print("пары людей, у которых два и более общих друзей:")
        for p1, p2, count in pairs:
            print(f"{p1} - {p2} (общих друзей: {count})")
    else:
        print("пар людей с двумя и более общими друзьями не найдено.")


if __name__ == "__main__":
    main()
