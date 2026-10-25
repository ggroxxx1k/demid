from random import randint
from datetime import date, datetime

FMT = "%d.%m.%Y"


def read_range(name):
    while True:
        try:
            low, high = map(int, input(f"введите диапазон {name} "
                                       "через пробел: ").split())
        except ValueError:
            print("нужно ввести ровно два целых числа через пробел.")
            continue
        if low > high:
            print("первое число не должно быть больше второго.")
            continue
        return low, high


def random_dates(n):
    days = read_range("дней")
    months = read_range("месяцев")
    years = read_range("годов")

    result = []
    for _ in range(n):
        day = randint(*days)
        month = randint(*months)
        year = randint(*years)
        result.append(f"{day:02d}.{month:02d}.{year:04d}")
    return result


def check_dates(*dates):
    valid = []
    for item in dates:
        try:
            valid.append(datetime.strptime(item, FMT).date())
        except ValueError:
            pass

    if not valid:
        return [], 0, None, None, []

    today = date.today()
    future = [d for d in valid if d > today]
    return valid, len(valid), min(valid), max(valid), future


def main():
    while True:
        try:
            n = int(input("введите количество случайных дат: "))
        except ValueError:
            print("нужно ввести целое число.")
            continue
        if n > 0:
            break
        print("количество должно быть больше нуля.")

    generated = random_dates(n)
    valid, count, earliest, latest, future = check_dates(*generated)

    print("==================================")
    print("все даты:          ", ", ".join(generated))
    print("кол-во корректных: ", count)
    if count == 0:
        print("корректных дат нет.")
        return
    print("корректные:        ", ", ".join(d.strftime(FMT) for d in valid))
    print("самая ранняя:      ", earliest.strftime(FMT))
    print("самая поздняя:     ", latest.strftime(FMT))
    print("будущие:           ", ", ".join(d.strftime(FMT) for d in future)
          or "нету")
   
          
main()