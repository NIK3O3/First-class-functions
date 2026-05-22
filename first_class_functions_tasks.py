from __future__ import annotations

import argparse
from typing import Any, Callable, Iterable, TypeVar


T = TypeVar("T")
R = TypeVar("R")


# ---------------------------------------------------------------------------
# Допоміжні функції
# ---------------------------------------------------------------------------

def print_header(title: str) -> None:
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)


# ---------------------------------------------------------------------------
# Базові функції для різних завдань
# ---------------------------------------------------------------------------

def square(x: int | float) -> int | float:
    return x * x


def add_one(x: int | float) -> int | float:
    return x + 1


def double(x: int | float) -> int | float:
    return x * 2


def add(a: int | float, b: int | float) -> int | float:
    return a + b


def subtract(a: int | float, b: int | float) -> int | float:
    return a - b


def multiply(a: int | float, b: int | float) -> int | float:
    return a * b


def divide(a: int | float, b: int | float) -> float | str:
    if b == 0:
        return "division by zero"

    return a / b


# ---------------------------------------------------------------------------
# Завдання 1. Присвоєння функції змінній
# ---------------------------------------------------------------------------

def task_1_assign_function_to_variable() -> None:
    print_header("Завдання 1. Присвоєння функції змінній")

    f = square

    print(f"square(5) = {square(5)}")
    print(f"f(5) = {f(5)}")
    print(f"f = {f}")

    print(
        "\nПояснення:\n"
        "- У Python функції є об'єктами першого класу.\n"
        "- Це означає, що функцію можна зберігати у змінній, передавати як аргумент "
        "і повертати з іншої функції.\n"
        "- Змінна f зберігає посилання на об'єкт функції square.\n"
        "- Тому f(5) викликає ту саму функцію, що й square(5)."
    )


# ---------------------------------------------------------------------------
# Завдання 2. Список функцій
# ---------------------------------------------------------------------------

def task_2_list_of_functions() -> None:
    print_header("Завдання 2. Список функцій")

    operations = [add_one, double, square]
    value = 10

    results = []

    for operation in operations:
        results.append(operation(value))

    print(f"value = {value}")
    print(f"operations = [add_one, double, square]")
    print(f"Результати: {results}")

    print("\nДетально:")
    for operation in operations:
        print(f"{operation.__name__}({value}) = {operation(value)}")

    print(
        "\nПояснення:\n"
        "- Список може зберігати функції так само, як числа або рядки.\n"
        "- Кожен елемент operations є посиланням на функцію.\n"
        "- Функцію зі списку можна викликати через operation(value)."
    )


# ---------------------------------------------------------------------------
# Завдання 3. Універсальна функція
# ---------------------------------------------------------------------------

def apply(func: Callable[[T], R], x: T) -> R:
    """
    Універсальна функція, яка приймає іншу функцію і значення.
    """
    return func(x)


def task_3_apply() -> None:
    print_header("Завдання 3. Універсальна функція")

    print(f"apply(square, 5) = {apply(square, 5)}")
    print(f"apply(double, 5) = {apply(double, 5)}")

    print(
        "\nПояснення:\n"
        "- apply приймає функцію func як параметр.\n"
        "- Потім apply викликає цю функцію для значення x.\n"
        "- Це приклад функції вищого порядку і демонстрація функцій першого класу."
    )


# ---------------------------------------------------------------------------
# Завдання 4. Калькулятор через функції
# ---------------------------------------------------------------------------

def calculate(
    operation: Callable[[int | float, int | float], int | float | str],
    a: int | float,
    b: int | float,
) -> int | float | str:
    """
    Калькулятор, у який операція передається як функція.
    """
    return operation(a, b)


def task_4_calculator_with_functions() -> None:
    print_header("Завдання 4. Калькулятор через функції")

    print(f"calculate(add, 10, 5) = {calculate(add, 10, 5)}")
    print(f"calculate(multiply, 10, 5) = {calculate(multiply, 10, 5)}")
    print(f"calculate(subtract, 10, 5) = {calculate(subtract, 10, 5)}")

    print(
        "\nПояснення:\n"
        "- calculate не має жорстко заданої операції.\n"
        "- Поведінка передається через параметр operation.\n"
        "- Так можна створити один універсальний механізм для різних обчислень."
    )


# ---------------------------------------------------------------------------
# Завдання 5. Map-подібна функція
# ---------------------------------------------------------------------------

def map_custom(func: Callable[[T], R], data: Iterable[T]) -> list[R]:
    """
    Власна map-подібна функція.
    """
    result = []

    for item in data:
        result.append(func(item))

    return result


def task_5_map_like_function() -> None:
    print_header("Завдання 5. Map-подібна функція")

    data = [1, 2, 3]

    result = map_custom(lambda x: x * x, data)

    print(f"data = {data}")
    print(f"map_custom(lambda x: x*x, [1,2,3]) = {result}")

    print(
        "\nПояснення:\n"
        "- map_custom приймає функцію і колекцію.\n"
        "- Функція застосовується до кожного елемента.\n"
        "- Результати збираються у новий список."
    )


# ---------------------------------------------------------------------------
# Завдання 6. Генератор функцій
# ---------------------------------------------------------------------------

def multiplier(n: int | float) -> Callable[[int | float], int | float]:
    """
    Повертає нову функцію, яка множить аргумент на n.
    """
    def inner(x: int | float) -> int | float:
        return x * n

    return inner


def task_6_function_generator() -> None:
    print_header("Завдання 6. Генератор функцій")

    times3 = multiplier(3)
    times10 = multiplier(10)

    print("times3 = multiplier(3)")
    print(f"times3(5) = {times3(5)}")

    print("\ntimes10 = multiplier(10)")
    print(f"times10(7) = {times10(7)}")

    print(
        "\nПояснення:\n"
        "- multiplier повертає функцію inner.\n"
        "- inner використовує n із зовнішньої функції.\n"
        "- Це можливо, бо функції в Python можна повертати як значення."
    )


# ---------------------------------------------------------------------------
# Завдання 7. Closure
# ---------------------------------------------------------------------------

def make_adder(n: int | float) -> Callable[[int | float], int | float]:
    """
    Повертає функцію, яка додає n до свого аргументу.
    """
    def inner(x: int | float) -> int | float:
        return x + n

    return inner


def task_7_closure() -> None:
    print_header("Завдання 7. Closure")

    add10 = make_adder(10)
    add100 = make_adder(100)

    print("add10 = make_adder(10)")
    print(f"add10(5) = {add10(5)}")

    print("\nadd100 = make_adder(100)")
    print(f"add100(5) = {add100(5)}")

    print(
        "\nПояснення:\n"
        "- Closure або замикання — це функція, яка пам'ятає змінні з області, "
        "де вона була створена.\n"
        "- add10 пам'ятає n = 10 навіть після завершення make_adder(10).\n"
        "- add100 пам'ятає n = 100.\n"
        "- Саме тому add10(5) і add100(5) дають різні результати."
    )


# ---------------------------------------------------------------------------
# Завдання 8. Таблиця операцій
# ---------------------------------------------------------------------------

def task_8_operations_table() -> None:
    print_header("Завдання 8. Таблиця операцій")

    operations: dict[str, Callable[[int | float, int | float], int | float | str]] = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    print(f"operations['+'](2, 3) = {operations['+'](2, 3)}")
    print(f"operations['-'](10, 4) = {operations['-'](10, 4)}")
    print(f"operations['*'](6, 7) = {operations['*'](6, 7)}")
    print(f"operations['/'](20, 5) = {operations['/'](20, 5)}")
    print(f"operations['/'](20, 0) = {operations['/'](20, 0)}")

    print(
        "\nПояснення:\n"
        "- Словник operations зберігає функції як значення.\n"
        "- Ключ '+' повертає функцію add.\n"
        "- Вираз operations['+'](2, 3) спочатку бере функцію зі словника, "
        "а потім викликає її."
    )


# ---------------------------------------------------------------------------
# Завдання 9. Динамічний вибір алгоритму
# ---------------------------------------------------------------------------

def sort_asc(data: list[int | float]) -> list[int | float]:
    return sorted(data)


def sort_desc(data: list[int | float]) -> list[int | float]:
    return sorted(data, reverse=True)


def task_9_dynamic_algorithm_selection() -> None:
    print_header("Завдання 9. Динамічний вибір алгоритму")

    strategies: dict[str, Callable[[list[int | float]], list[int | float]]] = {
        "asc": sort_asc,
        "desc": sort_desc,
    }

    data = [5, 1, 4, 2, 3]

    selected_strategy = "asc"
    result_asc = strategies[selected_strategy](data)

    selected_strategy = "desc"
    result_desc = strategies[selected_strategy](data)

    print(f"data = {data}")
    print(f"strategies['asc'](data) = {result_asc}")
    print(f"strategies['desc'](data) = {result_desc}")

    print(
        "\nПояснення:\n"
        "- Словник strategies дозволяє вибрати алгоритм за рядковим ключем.\n"
        "- Це зручно, коли вибір залежить від налаштувань, параметрів користувача або режиму роботи."
    )


# ---------------------------------------------------------------------------
# Завдання 10. Побудова pipeline
# ---------------------------------------------------------------------------

def pipeline(data: Any, steps: list[Callable[[Any], Any]]) -> Any:
    """
    Послідовно застосовує всі кроки до data.
    """
    result = data

    for step in steps:
        result = step(result)

    return result


def task_10_pipeline() -> None:
    print_header("Завдання 10. Побудова pipeline")

    result = pipeline(
        [1, 2, 3, 4],
        [
            lambda x: [i for i in x if i % 2 == 0],
            lambda x: [i * i for i in x],
        ],
    )

    print(
        "pipeline(\n"
        "    [1,2,3,4],\n"
        "    [\n"
        "        lambda x: [i for i in x if i % 2 == 0],\n"
        "        lambda x: [i*i for i in x]\n"
        "    ]\n"
        ")"
    )
    print(f"Результат: {result}")

    print(
        "\nПояснення:\n"
        "- Перший крок залишає тільки парні числа: [2, 4].\n"
        "- Другий крок підносить їх до квадрату: [4, 16].\n"
        "- steps — це список функцій, які виконуються послідовно."
    )


# ---------------------------------------------------------------------------
# Завдання 11. Обробка даних
# ---------------------------------------------------------------------------

def process(data: Iterable[T], func: Callable[[T], R]) -> list[R]:
    """
    Універсальна обробка даних через передану функцію.
    """
    result = []

    for item in data:
        result.append(func(item))

    return result


def task_11_data_processing() -> None:
    print_header("Завдання 11. Обробка даних")

    numbers = [1, 2, 3, 4, 5]

    squared = process(numbers, square)
    doubled = process(numbers, double)
    increased = process(numbers, add_one)

    print(f"numbers = {numbers}")
    print(f"process(numbers, square) = {squared}")
    print(f"process(numbers, double) = {doubled}")
    print(f"process(numbers, add_one) = {increased}")

    print(
        "\nПояснення:\n"
        "- process не знає конкретної операції наперед.\n"
        "- Операція передається як функція func.\n"
        "- Так одна функція process може виконувати різні сценарії обробки."
    )


# ---------------------------------------------------------------------------
# Завдання 12. Обробка транзакцій
# ---------------------------------------------------------------------------

def apply_tax(amount: float, tax: float = 0.20) -> float:
    return amount * (1 + tax)


def apply_discount(amount: float, discount: float = 0.10) -> float:
    return amount * (1 - discount)


def process_transactions(
    transactions: Iterable[float],
    operation: Callable[[float], float],
) -> list[float]:
    """
    Застосовує передану операцію до кожної транзакції.
    """
    return [operation(transaction) for transaction in transactions]


def task_12_transactions_processing() -> None:
    print_header("Завдання 12. Обробка транзакцій")

    transactions = [100, 200, 300]

    taxed = process_transactions(transactions, apply_tax)
    discounted = process_transactions(transactions, apply_discount)

    print(f"transactions = {transactions}")
    print(f"Після податку 20%: {taxed}")
    print(f"Після знижки 10%: {discounted}")

    print(
        "\nПояснення:\n"
        "- apply_tax і apply_discount — це окремі функції обробки.\n"
        "- process_transactions приймає потрібну функцію як параметр.\n"
        "- Тому один і той самий механізм можна використовувати для різних бізнес-правил."
    )


# ---------------------------------------------------------------------------
# Завдання 13. Rule Engine
# ---------------------------------------------------------------------------

def apply_rules(value: int | float, rules: Iterable[Callable[[int | float], int | float]]) -> int | float:
    """
    Послідовно застосовує правила до значення.
    """
    result = value

    for rule in rules:
        result = rule(result)

    return result


def task_13_rule_engine() -> None:
    print_header("Завдання 13. Rule Engine")

    rules = [
        lambda x: x + 10,
        lambda x: x * 2,
        lambda x: x - 5,
    ]

    value = 10
    result = apply_rules(value, rules)

    print(f"value = {value}")
    print("rules = [lambda x: x + 10, lambda x: x * 2, lambda x: x - 5]")
    print(f"apply_rules(value, rules) = {result}")

    print(
        "\nПояснення:\n"
        "- Початкове значення: 10.\n"
        "- Перше правило: 10 + 10 = 20.\n"
        "- Друге правило: 20 * 2 = 40.\n"
        "- Третє правило: 40 - 5 = 35.\n"
        "- Rule Engine дозволяє зберігати правила як список функцій."
    )


# ---------------------------------------------------------------------------
# Завдання 14. Functional Calculator Engine
# ---------------------------------------------------------------------------

def task_14_functional_calculator_engine() -> None:
    print_header("Завдання 14. Functional Calculator Engine")

    engine: dict[str, Callable[..., int | float | str]] = {
        "add": add,
        "mul": multiply,
        "square": square,
    }

    print("engine = {")
    print("    'add': add,")
    print("    'mul': multiply,")
    print("    'square': square,")
    print("}")

    print(f"\nengine['add'](2, 3) = {engine['add'](2, 3)}")
    print(f"engine['mul'](4, 5) = {engine['mul'](4, 5)}")
    print(f"engine['square'](6) = {engine['square'](6)}")

    commands = [
        ("add", (10, 5)),
        ("mul", (3, 7)),
        ("square", (9,)),
    ]

    print("\nВиконання команд через engine:")
    for command_name, args in commands:
        operation = engine[command_name]
        result = operation(*args)
        print(f"{command_name}{args} = {result}")

    print(
        "\nПояснення:\n"
        "- engine — це словник, де ключі є назвами операцій, а значення — функціями.\n"
        "- Так можна будувати прості обчислювальні системи з динамічним вибором операції.\n"
        "- Функції першого класу дозволяють зберігати бізнес-логіку у структурах даних."
    )


# ---------------------------------------------------------------------------
# Фінальний висновок
# ---------------------------------------------------------------------------

def print_final_conclusion() -> None:
    print_header("Висновок")

    print(
        "Функції першого класу означають, що функції можна використовувати як звичайні значення.\n"
        "У Python функцію можна:\n"
        "- присвоїти змінній;\n"
        "- покласти у список або словник;\n"
        "- передати як аргумент іншій функції;\n"
        "- повернути з іншої функції;\n"
        "- створити динамічний pipeline або rule engine.\n\n"
        "Це дає змогу писати гнучкіші програми, де поведінка передається як дані."
    )


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def run_selected_task(task_number: str) -> None:
    tasks: dict[str, Callable[[], None]] = {
        "1": task_1_assign_function_to_variable,
        "2": task_2_list_of_functions,
        "3": task_3_apply,
        "4": task_4_calculator_with_functions,
        "5": task_5_map_like_function,
        "6": task_6_function_generator,
        "7": task_7_closure,
        "8": task_8_operations_table,
        "9": task_9_dynamic_algorithm_selection,
        "10": task_10_pipeline,
        "11": task_11_data_processing,
        "12": task_12_transactions_processing,
        "13": task_13_rule_engine,
        "14": task_14_functional_calculator_engine,
    }

    if task_number == "all":
        for number in map(str, range(1, 15)):
            tasks[number]()
        print_final_conclusion()
        return

    if task_number not in tasks:
        available = ", ".join(["all"] + list(tasks.keys()))
        raise ValueError(f"Невідоме завдання: {task_number}. Доступні варіанти: {available}")

    tasks[task_number]()


def main() -> None:
    parser = argparse.ArgumentParser(description="Завдання з функцій першого класу у Python")
    parser.add_argument(
        "--task",
        default="all",
        help="Номер завдання: 1..14 або all. За замовчуванням: all",
    )

    args = parser.parse_args()
    run_selected_task(args.task)


if __name__ == "__main__":
    main()
