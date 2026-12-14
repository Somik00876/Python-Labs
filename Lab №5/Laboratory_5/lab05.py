from typing import TypedDict


class Request(TypedDict):
    title: str
    tags: set[str]




def modify_list(items: list[int]) -> None:
    print(f"  Внутри (до изменения): значение = {items}, id = {id(items)}")
    items.append(99)
    print(f"  Внутри (после изменения): значение = {items}, id = {id(items)}")


def modify_str(text: str) -> None:
    print(f"  Внутри (до присваивания): значение = {text!r}, id = {id(text)}")
    text = text + "!"
    print(f"  Внутри (после присваивания): значение = {text!r}, id = {id(text)}")


def modify_int(number: int) -> None:
    print(f"  Внутри (до присваивания): значение = {number}, id = {id(number)}")
    number = number + 10
    print(f"  Внутри (после присваивания): значение = {number}, id = {id(number)}")


def run_experiments() -> None:
    my_list = [1, 2, 3]
    print("=== Эксперимент 1: Список ===")
    print(f"До вызова: значение = {my_list}, id = {id(my_list)}")
    modify_list(my_list)
    print(f"После вызова: значение = {my_list}, id = {id(my_list)}\n")

    my_str = "Привет"
    print("=== Эксперимент 2: Строка ===")
    print(f"До вызова: значение = {my_str!r}, id = {id(my_str)}")
    modify_str(my_str)
    print(f"После вызова: значение = {my_str!r}, id = {id(my_str)}\n")

    my_num = 42
    print("=== Эксперимент 3: Число ===")
    print(f"До вызова: значение = {my_num}, id = {id(my_num)}")
    modify_int(my_num)
    print(f"После вызова: значение = {my_num}, id = {id(my_num)}\n")




def total_price(price, /, quantity=1, *, discount=0):
    return price * quantity * (1 - discount / 100)


def sum_prices(*prices):
    return sum(prices)


def product_card(name, **fields):
    card = {"name": name}
    card.update(fields)
    return card


assert total_price(100) == 100
assert total_price(100, 3) == 300
assert total_price(100, quantity=2, discount=10) == 180

assert sum_prices() == 0
assert sum_prices(25) == 25
assert sum_prices(10, 20, 5) == 35

assert product_card("Кабель") == {"name": "Кабель"}
assert product_card("Кабель", price=100) == {"name": "Кабель", "price": 100}
assert product_card("Мышь", price=500, wireless=True) == {
    "name": "Мышь",
    "price": 500,
    "wireless": True,
}

assert total_price(250, 2, discount=20) == 400
assert total_price(250, quantity=4) == 1000
assert sum_prices(100, 200, 300, 400) == 1000
assert product_card("Монитор", diagonal=27, ips=True) == {
    "name": "Монитор",
    "diagonal": 27,
    "ips": True,
}


def move_requests(
    source: list[Request],
    destination: list[Request],
    required_tags: set[str],
) -> list[Request]:
    """Перенести заявки из source в destination, если их теги содержат required_tags."""
    remaining: list[Request] = []
    for req in source:
        if required_tags.issubset(req["tags"]):
            destination.append(req)
        else:
            remaining.append(req)
    source[:] = remaining
    return destination


def test_move_single_request() -> None:
    """Тест 1: Подходит одна запись (пример из варианта)."""
    a: Request = {"title": "Установка", "tags": {"python", "dependencies"}}
    b: Request = {"title": "Медленный API", "tags": {"python", "backend"}}
    c: Request = {"title": "Логи", "tags": {"backend"}}
    source: list[Request] = [a, b]
    destination: list[Request] = [c]

    result = move_requests(source, destination, {"python", "backend"})

    assert source == [a]
    assert destination == [c, b]
    assert result is destination


def test_move_multiple_requests_in_order() -> None:
    """Тест 2: Подходят несколько записей подряд — сохраняется исходный порядок."""
    r1: Request = {"title": "Баг в БД", "tags": {"sql", "urgent", "backend"}}
    r2: Request = {"title": "Опечатка", "tags": {"frontend"}}
    r3: Request = {"title": "Утечка памяти", "tags": {"python", "urgent", "backend"}}
    r4: Request = {"title": "Таймаут", "tags": {"urgent", "network"}}
    source: list[Request] = [r1, r2, r3, r4]
    destination: list[Request] = []

    result = move_requests(source, destination, {"urgent", "backend"})

    assert source == [r2, r4]
    assert destination == [r1, r3]
    assert result is destination


def test_move_no_matching_requests() -> None:
    """Тест 3: Не подходит ни одна запись — списки остаются прежними."""
    r1: Request = {"title": "Дизайн", "tags": {"ui", "figma"}}
    r2: Request = {"title": "Вёрстка", "tags": {"html", "css"}}
    d1: Request = {"title": "Авторизация", "tags": {"python"}}
    source: list[Request] = [r1, r2]
    destination: list[Request] = [d1]

    result = move_requests(source, destination, {"devops"})

    assert source == [r1, r2]
    assert destination == [d1]
    assert result is destination


def test_move_from_empty_source() -> None:
    """Тест 4: Первый список пуст — функция не падает и возвращает второй список."""
    d1: Request = {"title": "Релиз", "tags": {"release"}}
    source: list[Request] = []
    destination: list[Request] = [d1]

    result = move_requests(source, destination, {"python"})

    assert source == []
    assert destination == [d1]
    assert result is destination


def test_move_preserve_existing_destination() -> None:
    """Тест 5: Во втором списке уже есть записи — они сохраняются в начале."""
    d1: Request = {"title": "Старая задача 1", "tags": {"archive"}}
    d2: Request = {"title": "Старая задача 2", "tags": {"archive"}}
    s1: Request = {"title": "Новая задача", "tags": {"python", "api"}}
    source: list[Request] = [s1]
    destination: list[Request] = [d1, d2]

    result = move_requests(source, destination, {"api"})

    assert source == []
    assert destination == [d1, d2, s1]
    assert result is destination


def test_move_empty_required_tags() -> None:
    """Тест 6 (особый случай): Пустое множество обязательных тегов — переносятся все заявки."""
    r1: Request = {"title": "Задача 1", "tags": {"python"}}
    r2: Request = {"title": "Задача 2", "tags": set()}
    source: list[Request] = [r1, r2]
    destination: list[Request] = []

    result = move_requests(source, destination, set())

    assert source == []
    assert destination == [r1, r2]
    assert result is destination


if __name__ == "__main__":
    run_experiments()
    test_move_single_request()
    test_move_multiple_requests_in_order()
    test_move_no_matching_requests()
    test_move_from_empty_source()
    test_move_preserve_existing_destination()
    test_move_empty_required_tags()
    print("Все проверки и тесты успешно пройдены!")
