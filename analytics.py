from generators.sales_generator import calculate_revenue, generate_top_products


def count_total_sales(sales):
    """Загальна кількість записів продажів у потоці"""
    count = 0
    for _ in sales:
        count += 1
    return count


def calculate_total_revenue(sales):
    """Загальна виручка за потоком продажів."""
    total = 0.0
    for amount in calculate_revenue(sales):
        total += amount
    return total


def calculate_average_check(sales):
    """середній чек"""
    total_revenue = 0.0
    count = 0
    for sale in sales:
        total_revenue += sale["quantity"] * sale["price"]
        count += 1

    if count == 0:
        return 0.0
    return total_revenue / count


def find_most_popular_product(sales):
    """найпопулярніший товар за загальною кількістю проданих"""
    quantities = {}
    for sale in sales:
        product = sale["product"]
        quantities[product] = quantities.get(product, 0) + sale["quantity"]

    if not quantities:
        return None
    return max(quantities.items(), key=lambda pair: pair[1])[0]


def find_most_profitable_category(sales):
    """найприбутковіша категорія за сумарною виручкою"""
    category_revenue = {}
    for sale in sales:
        category = sale["category"]
        category_revenue[category] = (
            category_revenue.get(category, 0.0) + sale["quantity"] * sale["price"]
        )

    if not category_revenue:
        return None
    return max(category_revenue.items(), key=lambda pair: pair[1])[0]


def get_top_5_products_by_revenue(sales):
    """топ 5 товарів за виручкою у вигляді списку"""
    return list(generate_top_products(sales, limit=5))


def collect_sales_summary(completed_sales):
    completed_count = 0
    total_revenue = 0.0
    product_quantities = {}
    product_revenues = {}
    category_revenues = {}

    for sale in completed_sales:
        revenue = sale["quantity"] * sale["price"]
        product = sale["product"]
        category = sale["category"]

        completed_count += 1
        total_revenue += revenue
        product_quantities[product] = product_quantities.get(product, 0) + sale["quantity"]
        product_revenues[product] = product_revenues.get(product, 0.0) + revenue
        category_revenues[category] = category_revenues.get(category, 0.0) + revenue

    average_check = (total_revenue / completed_count) if completed_count > 0 else 0.0
    most_popular = (
        max(product_quantities.items(), key=lambda pair: pair[1])[0]
        if product_quantities
        else "N/A"
    )
    most_profitable_cat = (
        max(category_revenues.items(), key=lambda pair: pair[1])[0]
        if category_revenues
        else "N/A"
    )
    top_5 = sorted(
        product_revenues.items(),
        key=lambda pair: pair[1],
        reverse=True,
    )[:5]

    return {
        "completed_sales": completed_count,
        "total_revenue": total_revenue,
        "average_check": average_check,
        "most_popular_product": most_popular,
        "most_profitable_category": most_profitable_cat,
        "top_5_products": top_5,
    }