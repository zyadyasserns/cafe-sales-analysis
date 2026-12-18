Cafe Sales Analysis
orders = {
"Espresso": 45,
"Latte": 60,
"Cappuccino": 38,
"Iced Coffee": 52
}
total_orders = sum(orders.values())
best_seller = max(orders, key=orders.get)
print("Total Orders:", total_orders)
print("Best Selling Drink:", best_seller)
