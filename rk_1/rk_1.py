class Computer:
    _id_counter = 1

    def __init__(self, model, price):
        self.id = Computer._id_counter
        Computer._id_counter += 1
        self.model = model
        self.price = price
        self.display_class_id = None  # Будет установлен позже


class DisplayClass:
    _id_counter = 1

    def __init__(self, name):
        self.id = DisplayClass._id_counter
        DisplayClass._id_counter += 1
        self.name = name


class ComputerDisplayClass:
    # Связь многие-ко-многим между Компьютером и Дисплейным классом
    def __init__(self, computer_id, display_class_id):
        self.computer_id = computer_id
        self.display_class_id = display_class_id


def create_test_data():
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
    computers[0].display_class_id = display_classes[0].id  # Dell в А101
    computers[1].display_class_id = display_classes[1].id  # HP в Б102
    computers[2].display_class_id = display_classes[2].id  # Lenovo в А201
    computers[3].display_class_id = display_classes[2].id  # Asus в А201
    computers[4].display_class_id = display_classes[1].id  # Acer в Б102

    # Создаем связи многие-ко-многим
    computer_display_classes = [
        ComputerDisplayClass(
            computers[0].id, display_classes[0].id),  # Dell в А101
        ComputerDisplayClass(
            computers[1].id, display_classes[1].id),  # HP в Б102
        ComputerDisplayClass(
            computers[2].id, display_classes[2].id),  # Lenovo в А201
        ComputerDisplayClass(
            computers[3].id, display_classes[2].id),  # Asus в А201
        ComputerDisplayClass(
            computers[4].id, display_classes[1].id),  # Acer в Б102

        # Dell также в А201
        ComputerDisplayClass(computers[0].id, display_classes[2].id),
        # Lenovo также в А101
        ComputerDisplayClass(computers[2].id, display_classes[0].id),
        # Asus также в Б102
        ComputerDisplayClass(computers[3].id, display_classes[1].id),
    ]

    return display_classes, computers, computer_display_classes


def main():
    display_classes, computers, computer_display_classes = create_test_data()

    print("=== СОЗДАННЫЕ ДАННЫЕ ===")
    print("\nДисплейные классы:")
    for dc in display_classes:
        print(f"  ID: {dc.id}, Название: {dc.name}")

    print("\nКомпьютеры:")
    for comp in computers:
        print(
            f"  ID: {comp.id}, Модель: {comp.model}, Цена: ${comp.price}, ID класса: {comp.display_class_id}")

    print("\nСвязи многие-ко-многим:")
    for link in computer_display_classes:
        comp_name = next((c.model for c in computers if c.id ==
                         link.computer_id), "Unknown")
        class_name = next(
            (d.name for d in display_classes if d.id == link.display_class_id), "Unknown")
        print(f"  {comp_name} -> {class_name}")

    print('\n\n=== ЗАДАНИЕ Г1 ===')
    print("Дисплейные классы начинающиеся с \"А\" (один-ко-многим):")
    # Ищем дисплейные классы корпуса А (начинаются с "А")
    first_floor_classes = [
        d for d in display_classes if d.name.startswith('А')]

    for dc in first_floor_classes:
        # Находим компьютеры в этом классе (связь один-ко-многим)
        class_computers = [c for c in computers if c.display_class_id == dc.id]
        if class_computers:
            computer_names = [comp.model for comp in class_computers]
            print(f"  {dc.name}: {computer_names}")
        else:
            print(f"  {dc.name}: нет компьютеров")

    print('\n=== ЗАДАНИЕ Г2 ===')
    print("Дисплейные классы с максимальной ценой компьютеров (один-ко-многим):")

    res_2_unsorted = []
    for d in display_classes:
        # Список компьютеров в дисплейном классе (один-ко-многим)
        d_computers = [c for c in computers if c.display_class_id == d.id]
        if d_computers:
            max_price = max(comp.price for comp in d_computers)
            res_2_unsorted.append((d.name, max_price))

    res_2 = sorted(res_2_unsorted, key=lambda x: x[1], reverse=True)
    for room, max_price in res_2:
        print(f"  {room}: ${max_price}")

    print('\n=== ЗАДАНИЕ Г3 ===')
    print("Все связанные компьютеры и дисплейные классы (многие-ко-многим):")

    res_3 = {}
    for d in display_classes:
        class_links = [
            link for link in computer_display_classes if link.display_class_id == d.id]
        if class_links:
            class_computers = []
            for link in class_links:
                computer = next(
                    (c for c in computers if c.id == link.computer_id), None)
                if computer:
                    class_computers.append(computer.model)
            # Убираем дубликаты (если компьютер связан несколько раз с одним классом)
            class_computers = list(dict.fromkeys(class_computers))
            res_3[d.name] = class_computers

    # Сортировка по номеру помещения
    res_3_sorted = dict(sorted(res_3.items(), key=lambda x: x[0]))
    for room, comp_models in res_3_sorted.items():
        print(f"  {room}: {comp_models}")


if __name__ == '__main__':
    main()
