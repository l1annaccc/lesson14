*Data Processing Engine*

Cтворено проєкт для аналізу продажів інтернет-магазину з потоковою обробкою даних на Python. Записи обробляються по черзі через ітерації, ітератори та генератори.

# Що тут реалізовано

- iterators/sales_iterator.py— клас `SalesIterator` для послідовного проходу по колекції продажів з можливістю відфільтрувати записи за потрібною категорією.
- generators/sales_generator.py — генератори 'read_sales()', 'filter_sales()', 'calculate_revenue()', generate_batches()' та 'generate_top_products()', а також додаткові генератори 'generate_sale_ids()' і 'fibonacci()'.
- services/analytics.py — функції для підрахунку загальної кількості продажів, загальної виручки, середнього чека, найпопулярнішого товару, найприбутковішої категорії та топ-5 товарів за виручкою.
- main.py — точка запуску, яка збирає обробку даних і виводить підсумковий звіт у консоль.
- data/sales.csv — таблиця з даними про продажі (понад 100 записів).

# Структура проєкту

data_processing_engine/
├── data/
│   └── sales.csv
├── iterators/
│   ├── __init__.py
│   └── sales_iterator.py
├── generators/
│   ├── __init__.py
│   └── sales_generator.py
├── services/
│   ├── __init__.py
│   └── analytics.py
├── main.py
└── README.md