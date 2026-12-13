def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Деление на ноль запрещено.")
    return a / b


def calculate_average(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("Список чисел пустой.")
    return sum(numbers) / len(numbers)


def parse_number(raw_value: str) -> float:
    return float(raw_value.strip().replace(",", "."))


def parse_number_list(raw_line: str) -> list[float]:
    parts = raw_line.strip().split()
    if not parts:
        raise ValueError("Строка не содержит чисел.")
    return [parse_number(part) for part in parts]


def print_help() -> None:
    print("\n--- Справка по использованию калькулятора ---")
    print("Пункты 1-4: базовые операции с двумя числами (поддерживаются целые и дробные через точку или запятую).")
    print("Пункт 5: среднее арифметическое — введите числа через пробел.")
    print("Пункт 6: помощь — выводит краткую справку по командам и формату ввода.")
    print("Пункт 7: завершить работу — выход из программы.")


def print_menu() -> None:
    print("\n=== Консольный калькулятор (v1) ===")
    print("1. Сложение")
    print("2. Вычитание")
    print("3. Умножение")
    print("4. Деление")
    print("5. Среднее арифметическое")
    print("6. Помощь")
    print("7. Завершить работу")


def main() -> None:
    operations = {
        "1": ("+", add),
        "2": ("-", subtract),
        "3": ("*", multiply),
        "4": ("/", divide),
    }

    while True:
        print_menu()
        choice = input("Выберите пункт меню (1-7): ").strip()

        if choice in operations:
            symbol, func = operations[choice]
            try:
                num1 = parse_number(input("Введите первое число: "))
                num2 = parse_number(input("Введите второе число: "))
                result = func(num1, num2)
                print(f"Результат: {num1:g} {symbol} {num2:g} = {result:g}")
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
            print_help()

        elif choice == "7":
            print("Завершение работы калькулятора.")
            break

        else:
            print("Неверный пункт меню. Попробуйте снова.")


if __name__ == "__main__":
    main()