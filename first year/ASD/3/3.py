import re


def get_latin_string():
    while True:
        try:
            text = input("введите строку только из латинских букв: ").strip()
            if not text:
                raise ValueError("пустая строка")
            if not re.fullmatch(r"[a-zA-Z]+", text):
                raise ValueError("недопустимые символы")
            return text
        except ValueError as err:
            if "пустая" in str(err):
                print("ошибка: строка не может быть пустой.")
            else:
                print("ошибка: нужно ввести только буквы латинского алфавита без пробелов и цифр.")


def encode_string(text):
    return re.sub(r"(.)\1*", lambda m: f"{m.group(1)}{len(m.group(0))}", text)


def decode_string(encoded_text):
    return re.sub(r"([a-zA-Z])(\d+)", lambda m: m.group(1) * int(m.group(2)), encoded_text)


original = get_latin_string()
encoded = encode_string(original)
decoded = decode_string(encoded)

print(f"исходная строка: {original}")
print(f"закодированная строка: {encoded}")
print(f"раскодированная строка: {decoded}")
if original == decoded:
    print("проверка пройдена: исходная и раскодированная строки совпадают.")
else:
    print("ошибка проверки: строки не совпадают.")
