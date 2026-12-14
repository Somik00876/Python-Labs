import sys
from typing import ClassVar


class DraftComputer:
    components: ClassVar[list[str]] = []

    def __init__(self, name):
        self.name = name


class DraftComputerFixed:
    def __init__(self, name):
        self.name = name
        self.components: list[str] = []

    def add_component(self, component):
        self.components.append(component)


def run_part01_experiment():
    print("=== 01. Эксперимент с общим и собственным списком ===")
    first = DraftComputer("Учебный ПК")
    second = DraftComputer("Сервер")
    first.components.append("SSD")
    print("DraftComputer first.components:", first.components)
    print("DraftComputer second.components:", second.components)
    print(
        "first.components is second.components:", first.components is second.components
    )

    fixed_first = DraftComputerFixed("Учебный ПК")
    fixed_second = DraftComputerFixed("Сервер")
    fixed_first.add_component("SSD")
    print("\nDraftComputerFixed fixed_first.components:", fixed_first.components)
    print("DraftComputerFixed fixed_second.components:", fixed_second.components)
    print(
        "fixed_first.components is fixed_second.components:",
        fixed_first.components is fixed_second.components,
    )

    alias = fixed_first
    alias.add_component("RAM")
    print(
        "После alias.add_component('RAM') -> fixed_first.components:",
        fixed_first.components,
    )
    print("fixed_second.components:", fixed_second.components)
    print("fixed_first is alias:", fixed_first is alias)
    print("fixed_first is fixed_second:", fixed_first is fixed_second)


def run_part02_practice():
    print("\n=== 02. Практикум: экземпляр, метод и состояние ===")
    obj1 = DraftComputerFixed("ПК-1")
    obj2 = DraftComputerFixed("ПК-2")
    obj1.add_component("SSD")
    DraftComputerFixed.add_component(obj2, "SSD")
    print("Наблюдение 1:", obj1.components, obj2.components)

    print("Наблюдение 2 (__dict__ obj1 до room):", obj1.__dict__)
    obj1.room = "204"  # type: ignore[attr-defined]
    print("Наблюдение 2 (__dict__ obj1 с room):", obj1.__dict__)
    print("Наблюдение 2 (есть ли room у obj2):", hasattr(obj2, "room"))

    saved = obj1.components
    obj1.add_component("GPU")
    print("Наблюдение 3 (saved после метода):", saved)
    saved.append("Блок питания")
    print("Наблюдение 3 (obj1.components после изменения saved):", obj1.components)


def _validate_non_empty_str(value: object, field_name: str) -> str:
    if not isinstance(value, str):
        raise TypeError(f"{field_name} должно быть строкой")
    normalized = value.strip()
    if not normalized:
        raise ValueError(f"{field_name} не может быть пустой строкой")
    return normalized


class Computer:
    """Учебная модель компьютера с проверкой состояния и снимком компонентов."""

    def __init__(self, name: str, memory_gb: int) -> None:
        self.name: str = _validate_non_empty_str(name, "Имя компьютера")
        self._memory_gb: int = 0
        self.memory_gb = memory_gb
        self._components: list[str] = []

    @property
    def memory_gb(self) -> int:
        return self._memory_gb

    @memory_gb.setter
    def memory_gb(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Объём памяти должен быть целым числом")
        if value <= 0:
            raise ValueError("Объём памяти должен быть положительным числом")
        self._memory_gb = value

    @property
    def components(self) -> tuple[str, ...]:
        return tuple(self._components)

    def add_component(self, component: str) -> None:
        normalized = _validate_non_empty_str(component, "Название компонента")
        self._components.append(normalized)

    def replace_component(self, old: str, new: str) -> int:
        """Заменить все точные вхождения old на new и вернуть количество замен."""
        norm_old = _validate_non_empty_str(old, "Старый компонент")
        norm_new = _validate_non_empty_str(new, "Новый компонент")

        count = 0
        for index, item in enumerate(self._components):
            if item == norm_old:
                count += 1
                if norm_old != norm_new:
                    self._components[index] = norm_new
        return count

    def __str__(self) -> str:
        return (
            f"{self.name}: {self._memory_gb} ГБ, компонентов: {len(self._components)}"
        )

    def __len__(self) -> int:
        return len(self._components)

    def __getitem__(self, index: int) -> str:
        if isinstance(index, bool) or not isinstance(index, int):
            raise TypeError("Индекс должен быть целым числом")
        return self._components[index]


def test_01_creation_and_normalization() -> None:
    pc = Computer("  Учебный ПК  ", 16)
    assert pc.name == "Учебный ПК"
    assert pc.memory_gb == 16
    assert pc.components == ()
    assert len(pc) == 0


def test_02_instances_independence() -> None:
    pc1 = Computer("ПК-1", 8)
    pc2 = Computer("ПК-2", 16)
    pc1.add_component("SSD")
    assert pc1.components == ("SSD",)
    assert pc2.components == ()


def test_03_add_component_and_snapshot() -> None:
    pc = Computer("Рабочая станция", 32)
    pc.add_component("  SSD  ")
    saved = pc.components
    pc.add_component("GPU")
    pc.add_component("SSD")

    assert saved == ("SSD",)
    assert pc.components == ("SSD", "GPU", "SSD")


def test_04_representation_and_indexing() -> None:
    pc = Computer("Учебный ПК", 16)
    empty_pc = Computer("Пустой", 8)

    try:
        _ = empty_pc[0]
    except IndexError:
        pass
    else:
        raise AssertionError("Ожидалось исключение IndexError для пустого компьютера")

    pc.add_component("CPU")
    pc.add_component("RAM")
    pc.add_component("SSD")

    assert str(pc) == "Учебный ПК: 16 ГБ, компонентов: 3"
    assert len(pc) == 3
    assert pc[0] == "CPU"
    assert pc[-1] == "SSD"

    try:
        _ = pc[3]
    except IndexError:
        pass
    else:
        raise AssertionError("Ожидалось исключение IndexError при выходе за границу")


def test_05_valid_memory_update() -> None:
    pc = Computer("Сервер", 32)
    pc.memory_gb = 64
    assert pc.memory_gb == 64


def test_06_invalid_memory_values() -> None:
    pc = Computer("Сервер", 32)

    for bad_val in (0, -16):
        try:
            pc.memory_gb = bad_val
        except ValueError:
            pass
        else:
            raise AssertionError(f"Ожидалось ValueError для memory_gb={bad_val}")
        assert pc.memory_gb == 32

    try:
        pc.memory_gb = "32"  # type: ignore[assignment]
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось TypeError для строки")
    assert pc.memory_gb == 32

    try:
        pc.memory_gb = True
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось TypeError для bool")
    assert pc.memory_gb == 32

    try:
        Computer("Тест", 0)
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось ValueError в конструкторе при memory_gb=0")

    try:
        Computer("Тест", False)
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось TypeError в конструкторе при memory_gb=False")


def test_07_invalid_strings() -> None:
    for bad_name in ("", "   "):
        try:
            Computer(bad_name, 16)
        except ValueError:
            pass
        else:
            raise AssertionError("Ожидалось ValueError для пустого имени")

    try:
        Computer(123, 16)  # type: ignore[arg-type]
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось TypeError для нестрокового имени")

    pc = Computer("ПК", 16)
    pc.add_component("SSD")

    for bad_comp in ("", "   "):
        try:
            pc.add_component(bad_comp)
        except ValueError:
            pass
        else:
            raise AssertionError("Ожидалось ValueError для пустого компонента")
        assert pc.components == ("SSD",)

    try:
        pc.add_component(None)  # type: ignore[arg-type]
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось TypeError для нестрокового компонента")
    assert pc.components == ("SSD",)


def test_08_components_readonly() -> None:
    pc = Computer("ПК", 16)
    pc.add_component("CPU")

    try:
        pc.components = ("GPU",)  # type: ignore[misc]
    except AttributeError:
        pass
    else:
        raise AssertionError("Ожидалось AttributeError при записи в components")

    assert pc.components == ("CPU",)


def test_09_variant_main_case() -> None:
    pc = Computer("Учебный ПК", 16)
    pc.add_component("HDD")
    pc.add_component("GPU")
    pc.add_component("HDD")
    pc.add_component("HDD 1 TB")

    replaced = pc.replace_component("HDD", "SSD")

    assert replaced == 2
    assert pc.components == ("SSD", "GPU", "SSD", "HDD 1 TB")
    assert len(pc) == 4


def test_10_variant_edge_cases() -> None:
    empty_pc = Computer("Пустой", 8)
    assert empty_pc.replace_component("HDD", "SSD") == 0
    assert empty_pc.components == ()

    pc = Computer("Рабочий", 16)
    pc.add_component("HDD")
    pc.add_component("RAM")
    assert pc.replace_component("NVMe", "SSD") == 0
    assert pc.replace_component("  HDD  ", "  SSD  ") == 1
    assert pc.components == ("SSD", "RAM")

    assert pc.replace_component("  SSD ", "SSD") == 1
    assert pc.components == ("SSD", "RAM")

    try:
        pc.replace_component("SSD", "   ")
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось ValueError для пустого new")
    assert pc.components == ("SSD", "RAM")

    try:
        pc.replace_component("SSD", 123)  # type: ignore[arg-type]
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось TypeError для нестрокового new")
    assert pc.components == ("SSD", "RAM")

    try:
        pc.replace_component("", "SSD")
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось ValueError для пустого old")
    assert pc.components == ("SSD", "RAM")


class RegularPoint:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class SlottedPoint:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


def run_part07_slots_experiment():
    print("\n=== 07. Эксперимент: обычный объект и __slots__ ===")
    print("Версия Python:", sys.version)

    reg = RegularPoint(1, 2)
    slot = SlottedPoint(1, 2)

    reg.x = 10
    slot.x = 10
    print("1. Изменение x: reg.x =", reg.x, "| slot.x =", slot.x)

    reg.z = 30
    try:
        slot.z = 30
    except AttributeError as err:
        print(
            "2. Новый атрибут z у SlottedPoint вызвал:", type(err).__name__, "->", err
        )

    print("3. hasattr(reg, '__dict__'):", hasattr(reg, "__dict__"))
    print("   hasattr(slot, '__dict__'):", hasattr(slot, "__dict__"))

    reg.x = "текст"
    slot.x = "текст"
    print("4. Запись строки в x разрешена в обоих:", reg.x, "|", slot.x)

    print("5. sys.getsizeof(reg):", sys.getsizeof(reg), "байт")
    print("   sys.getsizeof(reg.__dict__):", sys.getsizeof(reg.__dict__), "байт")
    print("   sys.getsizeof(slot):", sys.getsizeof(slot), "байт")


if __name__ == "__main__":
    run_part01_experiment()
    run_part02_practice()

    test_01_creation_and_normalization()
    test_02_instances_independence()
    test_03_add_component_and_snapshot()
    test_04_representation_and_indexing()
    test_05_valid_memory_update()
    test_06_invalid_memory_values()
    test_07_invalid_strings()
    test_08_components_readonly()
    test_09_variant_main_case()
    test_10_variant_edge_cases()
    print("\nВсе 10 тестовых сценариев успешно пройдены!")

    run_part07_slots_experiment()
