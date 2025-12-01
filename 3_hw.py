
def task_2(num1: float, num2: float) -> None:
    """
    # 2. Функция на вход получает два произвольных числа. Вывести в консоль наибольшее из чисел.
    """
    print(f"Наибольшее число: {max(num1, num2)}")


print("=== Задача 2 ===")
task_2(15, 8)
task_2(3, 20)


def task_3(num1: float, num2: float) -> None:
    """
    # 3. Функция на вход получает два произвольных числа.
    Вывести в консоль “yes”, если они отличаются друг от друга на 135, иначе “No”
    """
    if abs(num1 - num2) == 135:
        print("yes")
    else:
        print("No")


print("\n=== Задача 3 ===")
task_3(100, 235)
task_3(50, 185)
task_3(10, 20)


def task_4(month: int) -> None:
    """
    # 4. Функция на вход получает произвольное число от 1 до 12 (номер месяца). Вывести название сезона года в консоль
    # (зима, весна, лето, осень)
    :param month: месяц
    :return:
    """
    if month in [12, 1, 2]:
        print("зима")
    elif month in [3, 4, 5]:
        print("весна")
    elif month in [6, 7, 8]:
        print("лето")
    elif month in [9, 10, 11]:
        print("осень")
    else:
        print("Неверный номер месяца")


print("\n=== Задача 4 ===")
task_4(1)
task_4(6)
task_4(9)
task_4(12)


def task_5(num1: float, num2: float, num3: float) -> None:
    """
    # 5. Функция на вход получает три произвольных числа.
    Если все числа больше 10, то вывести на экран “yes”, иначе “no”.
    :param num1: Произвольное число.
    :param num2: Произвольное число.
    :param num3: Произвольное число.
    :return:
    """
    if num1 > 10 and num2 > 10 and num3 > 10:
        print("yes")
    else:
        print("no")


print("\n=== Задача 5 ===")
task_5(15, 20, 25)
task_5(15, 5, 25)
task_5(8, 12, 30)


def task_6(numbers: list) -> None:
    """
    # 6. Функция на вход получает список, состоящий из 5 произвольных чисел.
    Найти количество положительных чисел среди них.
    :param numbers: Произвольный список чисел.
    :return:
    """
    positive_count = sum(1 for num in numbers if num > 0)
    print(f"Количество положительных чисел: {positive_count}")


print("\n=== Задача 6 ===")
task_6([1, -2, 3, -4, 5])
task_6([-1, -2, -3, -4, -5])
task_6([10, 20, 30, 40, 50])


def task_7(years: int, months: int) -> None:
    """
    # 7. Функция на вход получает 2 переменные.
    # a. Кол-во лет (int)
    # b. Кол-во месяцев (int)
    # Вывести в консоль количество дней за это время. Считать, что в каждом месяце 29 дней.
    :param years: Кол-во лет.
    :param months: Кол-во месяцев.
    :return:
    """
    total_days = years * 12 * 29 + months * 29
    print(f"Количество дней: {total_days}")


print("\n=== Задача 7 ===")
task_7(2, 3)
task_7(0, 5)
task_7(1, 0)