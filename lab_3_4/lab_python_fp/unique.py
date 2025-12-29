# unique.py
class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get('ignore_case', False)
        self.seen = set()
        self.next_item = None
        self._get_next_item()

    def _get_next_item(self):
        while True:
            try:
                item = next(self.items)
                key = item

                if self.ignore_case and isinstance(item, str):
                    key = item.lower()

                if key not in self.seen:
                    self.seen.add(key)
                    self.next_item = item
                    return
            except StopIteration:
                self.next_item = None
                return

    def __next__(self):
        if self.next_item is None:
            raise StopIteration

        item = self.next_item
        self._get_next_item()
        return item

    def __iter__(self):
        return self


if __name__ == "__main__":
    print("Тест 1 (числа):")
    data1 = [1, 1, 1, 1, 1, 2, 2, 2, 2, 2]
    for item in Unique(data1):
        print(item, end=" ")
    print()

    print("\nТест 2 (генератор):")
    from gen_random import gen_random
    for item in Unique(gen_random(10, 1, 3)):
        print(item, end=" ")
    print()

    print("\nТест 3 (строки, ignore_case=False):")
    data3 = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    for item in Unique(data3):
        print(item, end=" ")
    print()

    print("\nТест 4 (строки, ignore_case=True):")
    for item in Unique(data3, ignore_case=True):
        print(item, end=" ")
    print()
