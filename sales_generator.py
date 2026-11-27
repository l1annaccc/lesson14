import csv
from itertools import islice


def read_sales(file_path):
    """читає CSV-файл построково та повертає словник одного продажу """
    with open(file_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            yield {
                "id": int(row["id"]),
                "product": row["product"].strip(),
                "category": row["category"].strip(),
                "quantity": int(row["quantity"]),
                "price": float(row["price"]),
                "status": row["status"].strip().lower(),
            }


def filter_sales(sales, status="completed"):
    """фільтрує потік продажів за статусом"""
    target_status = status.lower() if status is not None else None
    for sale in sales:
        if target_status is None or sale["status"] == target_status:
            yield sale


def calculate_revenue(sales):
    """ повертає послідовність проміжних значень виручки"""
    for sale in sales:
        yield sale["quantity"] * sale["price"]


def generate_batches(items, batch_size):
    """розбиває вхідний потік списки заданого розміру."""
    if batch_size <= 0:
        raise ValueError("batch_size повинен бути більшим за 0")

    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == batch_size:
            yield batch
            batch = []

    if batch:
        yield batch


def generate_top_products(sales, limit=5):
    """віддає топ-N товарів за виручкою у вигляді кортежів"""
    revenue_by_product = {}
    for sale in sales:
        product = sale["product"]
        revenue = sale["quantity"] * sale["price"]
        revenue_by_product[product] = revenue_by_product.get(product, 0.0) + revenue

    top_items = sorted(
        revenue_by_product.items(),
        key=lambda pair: pair[1],
        reverse=True,
    )[:limit]

    yield from top_items


def generate_sale_ids(start=1):
    """генератор унікальних ID продажів"""
    current_id = start
    while True:
        yield current_id
        current_id += 1


def fibonacci(n):
    """генератор послідовності Фібоначчі для перших n значень"""
    if n < 0:
        raise ValueError("n не може бути від'ємним")

    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b