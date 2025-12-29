# test_rk1.py
import unittest
from rk1_refactored import *


class TestRK1(unittest.TestCase):

    def setUp(self):
        """Подготовка тестовых данных перед каждым тестом"""
        self.display_classes, self.computers, self.computer_display_classes = create_test_data()

    def test_task_1_display_classes_starting_with_A(self):
        """Тест задания Г1: дисплейные классы, начинающиеся с 'А'"""
        result = task_1(self.display_classes, self.computers)

        # Проверяем, что результат содержит только классы, начинающиеся с 'А'
        self.assertEqual(set(result.keys()), {'А101', 'А201'})

        # Проверяем содержание
        self.assertEqual(result['А101'], ['Dell XPS'])
        self.assertEqual(sorted(result['А201']), sorted(
            ['Lenovo ThinkPad', 'Asus ROG']))

        # Проверяем, что класс Б102 не присутствует
        self.assertNotIn('Б102', result)

    def test_task_2_max_price_per_display_class(self):
        """Тест задания Г2: максимальная цена компьютеров в каждом дисплейном классе"""
        result = task_2(self.display_classes, self.computers)

        # Проверяем количество записей
        self.assertEqual(len(result), 3)

        # Проверяем значения максимальных цен
        expected_results = [
            ('А201', 2000),  # Максимальная цена Asus ROG
            ('А101', 1500),  # Максимальная цена Dell XPS
            ('Б102', 1200),  # Максимальная цена HP Pavilion
        ]

        for (expected_room, expected_price), (actual_room, actual_price) in zip(expected_results, result):
            self.assertEqual(expected_room, actual_room)
            self.assertEqual(expected_price, actual_price)

        # Проверяем сортировку по убыванию цены
        prices = [price for _, price in result]
        self.assertEqual(prices, sorted(prices, reverse=True))

    def test_task_3_many_to_many_relationships(self):
        """Тест задания Г3: связи многие-ко-многим"""
        result = task_3(self.display_classes, self.computers,
                        self.computer_display_classes)

        # Проверяем, что все дисплейные классы присутствуют
        self.assertEqual(set(result.keys()), {'А101', 'А201', 'Б102'})

        # Проверяем содержание (с учетом того, что порядок компьютеров может быть разным)
        self.assertEqual(set(result['А101']), {'Dell XPS', 'Lenovo ThinkPad'})
        self.assertEqual(set(result['А201']), {
                         'Lenovo ThinkPad', 'Asus ROG', 'Dell XPS'})
        self.assertEqual(set(result['Б102']), {
                         'HP Pavilion', 'Acer Nitro', 'Asus ROG'})

        # Проверяем сортировку по названиям классов
        class_names = list(result.keys())
        self.assertEqual(class_names, sorted(class_names))

    def test_task_1_empty_data(self):
        """Тест задания Г1 с пустыми данными"""
        empty_display_classes = []
        empty_computers = []

        result = task_1(empty_display_classes, empty_computers)
        self.assertEqual(result, {})

    def test_task_2_no_computers_in_class(self):
        """Тест задания Г2: дисплейный класс без компьютеров"""
        # Создаем тестовые данные с пустым дисплейным классом
        dc1 = DisplayClass('А101')
        dc2 = DisplayClass('Б102')

        comp1 = Computer('Dell XPS', 1500)
        comp1.display_class_id = dc1.id

        result = task_2([dc1, dc2], [comp1])

        # Проверяем, что только класс с компьютерами включен в результат
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][0], 'А101')
        self.assertEqual(result[0][1], 1500)


if __name__ == '__main__':
    unittest.main(verbosity=2)
