from generators.sales_generator import filter_sales, read_sales
from services.analytics import count_total_sales

FILE_PATH = "data/sales.csv"


def main():
    total_sales = count_total_sales(read_sales(FILE_PATH))
    completed_sales = filter_sales(read_sales(FILE_PATH), status="completed")

    completed_count = 0
    total_revenue = 0.0
    product_qty = {}
    product_rev = {}
    category_rev = {}

    for sale in completed_sales:
        revenue = sale["quantity"] * sale["price"]
        product = sale["product"]
        category = sale["category"]

        completed_count += 1
        total_revenue += revenue
        product_qty[product] = product_qty.get(product, 0) + sale["quantity"]
        product_rev[product] = product_rev.get(product, 0.0) + revenue
        category_rev[category] = category_rev.get(category, 0.0) + revenue

    avg_check = total_revenue / completed_count if completed_count else 0.0
    popular_product = max(product_qty.items(), key=lambda x: x[1])[0] if product_qty else "N/A"
    best_category = max(category_rev.items(), key=lambda x: x[1])[0] if category_rev else "N/A"
    top_5 = sorted(product_rev.items(), key=lambda x: x[1], reverse=True)[:5]

    print("========== SALES ANALYTICS ==========")
    print(f"Total sales: {total_sales}")
    print(f"Completed sales: {completed_count}")
    print(f"Total revenue: {total_revenue:.2f}")
    print(f"Average check: {avg_check:.2f}")
    print(f"Most popular product: {popular_product}")
    print(f"Most profitable category: {best_category}")
    print("Top 5 products:")
    for i, (product, rev) in enumerate(top_5, start=1):
        print(f"{i}. {product} - {rev:.2f}")
    print("=====================================")


if __name__ == "__main__":
    main()
    