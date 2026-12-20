import re
from functools import reduce


def get_lines_count():
    while True:
        try:
            raw_n = input("введите количество строк N (целое число от 1): ").strip()
            count = int(raw_n)
            if count <= 0:
                print("ошибка: количество строк должно быть больше нуля.")
                continue
            return count
        except ValueError:
            print("ошибка: нужно ввести одно целое число без букв.")


def parse_purchase(line):
    pattern = re.compile(
        r"^(\S(?:.*\S)?)\s+---\s+(\d+(?:,\d{2})?)\s+(?:руб|коп)\.$"
    )
    match = pattern.match(line)
    if not match:
        return None

    name = match.group(1)
    price_str = match.group(2).replace(",", ".")
    price = float(price_str)
    return name, price


n = get_lines_count()
valid_purchases = []
invalid_count = 0

print(f"введите {n} строк в формате: название --- цена руб. (или коп.)")
for i in range(n):
    line = input(f"строка {i + 1}: ").strip()
    parsed = parse_purchase(line)
    if parsed is None:
        invalid_count += 1
    else:
        valid_purchases.append(parsed)

expensive = list(filter(lambda item: item[1] >= 1000.0, valid_purchases))
expensive.sort(key=lambda item: (-item[1], item[0]))

total_sum = reduce(lambda acc, item: acc + item[1], valid_purchases, 0.0)

print()
for name, price in expensive:
    print(f"{name}: {price:.2f}")
print(f"итого: {total_sum:.2f}")
print(f"некорректных строк: {invalid_count}")
