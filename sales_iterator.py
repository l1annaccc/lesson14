class SalesIterator:
    """Ітератор для послідовного обходу колекції продажів."""
    def __init__(self, sales, category=None):
        self.sales = sales
        self.category = category
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.index < len(self.sales):
            sale = self.sales[self.index]
            self.index += 1

            if self.category is None or sale.get("category") == self.category:
                return sale

        raise StopIteration