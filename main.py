def add(a: float, b: float) -> float:
    """Возвращает сумму двух чисел."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Возвращает разность двух чисел."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Возвращает произведение двух чисел."""
    return a * b


def divide(a: float, b: float) -> float:
    """Возвращает частное от деления a на b."""
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно.")
    return a / b


def calculate_average(numbers: list[float]) -> float:
    """Вычисляет среднее арифметическое списка чисел."""
    if not numbers:
        raise ValueError("Список чисел не может быть пустым.")
    return sum(numbers) / len(numbers)


def parse_number(raw_value: str) -> float:
    """Преобразует строку в число с плавающей точкой."""
    try:
        return float(raw_value.strip().replace(",", "."))
    except ValueError as exc:
        raise ValueError(f"Введено некорректное число: «{raw_value}».") from exc


def parse_number_list(raw_line: str) -> list[float]:
    """Преобразует строку чисел через пробел в список float."""
    parts = raw_line.strip().split()
    if not parts:
        raise ValueError("Список чисел не может быть пустым.")
    return [parse_number(part) for part in parts]


def print_menu() -> None:
    """Выводит главное меню консольного калькулятора."""
    print("\n--- Консольный калькулятор v1.1 ---")
    print("1. Сложение")
    print("2. Вычитание")
    print("3. Умножение")
    print("4. Деление")
    print("5. Среднее арифметическое списка чисел")
    print("6. Завершить работу")


def main() -> None:
    """Запускает основной цикл работы калькулятора."""
    operations = {
        "1": ("+", add),
        "2": ("-", subtract),
        "3": ("*", multiply),
        "4": ("/", divide),
    }

    while True:
        print_menu()
        choice = input("Выберите пункт меню (1-6): ").strip()

        if choice in operations:
            symbol, func = operations[choice]
            try:
                num1 = parse_number(input("Введите первое число: "))
                num2 = parse_number(input("Введите второе число: "))
                result = func(num1, num2)
                print(f"Результат: {num1} {symbol} {num2} = {result:g}")
            except (ValueError, ZeroDivisionError) as err:
                print(f"Ошибка: {err}")

        elif choice == "5":
            raw_list = input("Введите числа через пробел: ")
            try:
                numbers = parse_number_list(raw_list)
                avg = calculate_average(numbers)
                print(f"Среднее арифметическое: {avg:g}")
            except ValueError as err:
                print(f"Ошибка: {err}")

        elif choice == "6":
            print("Работа калькулятора завершена.")
            break

        else:
            print("Ошибка: выберите пункт меню от 1 до 6.")


if __name__ == "__main__":
    main()