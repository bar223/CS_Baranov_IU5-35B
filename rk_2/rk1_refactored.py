# rk1_refactored.py
class Computer:
    _id_counter = 1

    def __init__(self, model, price):
        self.id = Computer._id_counter
        Computer._id_counter += 1
        self.model = model
        self.price = price
        self.display_class_id = None


class DisplayClass:
    _id_counter = 1

    def __init__(self, name):
        self.id = DisplayClass._id_counter
        DisplayClass._id_counter += 1
        self.name = name


class ComputerDisplayClass:
    def __init__(self, computer_id, display_class_id):
        self.computer_id = computer_id
        self.display_class_id = display_class_id


def create_test_data():
    """Создание тестовых данных"""
    display_classes = [
        DisplayClass('А101'),
        DisplayClass('Б102'),
        DisplayClass('А201'),
    ]

    computers = [
        Computer('Dell XPS', 1500),
        Computer('HP Pavilion', 1200),
        Computer('Lenovo ThinkPad', 1300),
        Computer('Asus ROG', 2000),
        Computer('Acer Nitro', 1100),
    ]

    # Устанавливаем связи один-ко-многим
    computers[0].display_class_id = display_classes[0].id
    computers[1].display_class_id = display_classes[1].id
    computers[2].display_class_id = display_classes[2].id
    computers[3].display_class_id = display_classes[2].id
    computers[4].display_class_id = display_classes[1].id

    # Создаем связи многие-ко-многим
    computer_display_classes = [
        ComputerDisplayClass(computers[0].id, display_classes[0].id),
        ComputerDisplayClass(computers[1].id, display_classes[1].id),
        ComputerDisplayClass(computers[2].id, display_classes[2].id),
        ComputerDisplayClass(computers[3].id, display_classes[2].id),
        ComputerDisplayClass(computers[4].id, display_classes[1].id),
        ComputerDisplayClass(computers[0].id, display_classes[2].id),
        ComputerDisplayClass(computers[2].id, display_classes[0].id),
        ComputerDisplayClass(computers[3].id, display_classes[1].id),
    ]

    return display_classes, computers, computer_display_classes


def task_1(display_classes, computers):
    """Задание Г1: Дисплейные классы начинающиеся с 'А' (один-ко-многим)"""
    result = {}
    first_floor_classes = [
        d for d in display_classes if d.name.startswith('А')]

    for dc in first_floor_classes:
        class_computers = [c for c in computers if c.display_class_id == dc.id]
        if class_computers:
            result[dc.name] = [comp.model for comp in class_computers]
        else:
            result[dc.name] = []

    return result


def task_2(display_classes, computers):
    """Задание Г2: Дисплейные классы с максимальной ценой компьютеров (один-ко-многим)"""
    result = []
    for d in display_classes:
        d_computers = [c for c in computers if c.display_class_id == d.id]
        if d_computers:
            max_price = max(comp.price for comp in d_computers)
            result.append((d.name, max_price))

    return sorted(result, key=lambda x: x[1], reverse=True)


def task_3(display_classes, computers, computer_display_classes):
    """Задание Г3: Все связанные компьютеры и дисплейные классы (многие-ко-многим)"""
    result = {}
    for d in display_classes:
        class_links = [link for link in computer_display_classes
                       if link.display_class_id == d.id]
        if class_links:
            class_computers = []
            for link in class_links:
                computer = next((c for c in computers
                                 if c.id == link.computer_id), None)
                if computer:
                    class_computers.append(computer.model)
            # Убираем дубликаты
            class_computers = list(dict.fromkeys(class_computers))
            result[d.name] = class_computers

    return dict(sorted(result.items()))


def main():
    """Основная функция для вывода результатов"""
    display_classes, computers, computer_display_classes = create_test_data()

    print("=== СОЗДАННЫЕ ДАННЫЕ ===")
    print("\nДисплейные классы:")
    for dc in display_classes:
        print(f"  ID: {dc.id}, Название: {dc.name}")

    print("\nКомпьютеры:")
    for comp in computers:
        print(f"  ID: {comp.id}, Модель: {comp.model}, "
              f"Цена: ${comp.price}, ID класса: {comp.display_class_id}")

    print("\nСвязи многие-ко-многим:")
    for link in computer_display_classes:
        comp_name = next((c.model for c in computers
                         if c.id == link.computer_id), "Unknown")
        class_name = next((d.name for d in display_classes
                          if d.id == link.display_class_id), "Unknown")
        print(f"  {comp_name} -> {class_name}")

    # Выполнение заданий
    print('\n\n=== ЗАДАНИЕ Г1 ===')
    print("Дисплейные классы начинающиеся с \"А\" (один-ко-многим):")
    result1 = task_1(display_classes, computers)
    for room, comp_models in result1.items():
        print(f"  {room}: {comp_models}")

    print('\n=== ЗАДАНИЕ Г2 ===')
    print("Дисплейные классы с максимальной ценой компьютеров (один-ко-многим):")
    result2 = task_2(display_classes, computers)
    for room, max_price in result2:
        print(f"  {room}: ${max_price}")

    print('\n=== ЗАДАНИЕ Г3 ===')
    print("Все связанные компьютеры и дисплейные классы (многие-ко-многим):")
    result3 = task_3(display_classes, computers, computer_display_classes)
    for room, comp_models in result3.items():
        print(f"  {room}: {comp_models}")


if __name__ == '__main__':
    main()
