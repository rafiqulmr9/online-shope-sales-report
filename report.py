
import shop_utils

orders = [
    {"id": 101, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 2},
               {"name": "Cap", "price": 200, "qty": 1}]},

    {"id": 102, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "Panjabi", "price": 1200, "qty": 1}]},

    {"id": 103, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 1},
               {"name": "Panjabi", "price": 1200, "qty": 1}]},

    {"id": 104, "customer": "Tania", "district": "Sylhet",
     "items": [{"name": "Cap", "price": 200, "qty": 3}]},

    {"id": 105, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "T-shirt", "price": 350, "qty": 4}]}
]


# 1. Individual Order Report

total_sales = 0
total_delivery = 0

print("===== ORDER DETAILS =====")

for order in orders:
    product_total = shop_utils.order_total(order)
    delivery = shop_utils.delivery_charge(order["district"])
    grand_total = product_total + delivery

    total_sales += product_total
    total_delivery += delivery

    print(f"Order #{order['id']}")
    print("Product Price:", product_total)
    print("Delivery Charge:", delivery)
    print("Total:", grand_total)
    print("------------------------")


# 2. Total Collection Report

print("\n===== COLLECTION REPORT =====")

total_collection = total_sales + total_delivery

print("Total Product Sales:", total_sales)
print("Total Delivery Charge:", total_delivery)
print("Total Collection:", total_collection)


# 3. Product Sales Report

product_sales = {}

for order in orders:
    for item in order["items"]:

        name = item["name"]
        qty = item["qty"]
        amount = item["price"] * qty

        if name not in product_sales:
            product_sales[name] = {
                "qty": 0,
                "total": 0
            }

        product_sales[name]["qty"] += qty
        product_sales[name]["total"] += amount


print("\n===== PRODUCT SALES =====")

sorted_products = sorted(
    product_sales.items(),
    key=lambda x: x[1]["total"],
    reverse=True
)

for name, data in sorted_products:
    print(
        name,
        "| Quantity:", data["qty"],
        "| Sales:", data["total"]
    )


# 4. District Sales Report

district_sales = {}

for order in orders:
    district = order["district"]
    amount = shop_utils.order_total(order)

    if district not in district_sales:
        district_sales[district] = 0

    district_sales[district] += amount


print("\n===== DISTRICT SALES =====")

for district, amount in district_sales.items():
    print(district, ":", amount)

best_district = max(
    district_sales,
    key=district_sales.get
)

print("Best District:", best_district)


# 5. Best Customer Report

customer_sales = {}

for order in orders:
    customer = order["customer"]
    amount = shop_utils.order_total(order)

    if customer not in customer_sales:
        customer_sales[customer] = 0

    customer_sales[customer] += amount


best_customer = max(
    customer_sales,
    key=customer_sales.get
)

print("\n===== BEST CUSTOMER =====")
print("Customer:", best_customer)
print("Total Purchase:", customer_sales[best_customer])


# 6. Largest Order

largest_order = max(
    orders,
    key=shop_utils.order_total
)

print("\n===== LARGEST ORDER =====")
print("Order ID:", largest_order["id"])
print("Amount:", shop_utils.order_total(largest_order))


# 7. Unique District Count (Set)

districts = set()

for order in orders:
    districts.add(order["district"])

print("\n===== DISTRICT COUNT =====")
print("Unique Districts:", len(districts))
print("District Names:", districts)
