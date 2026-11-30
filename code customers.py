# 1) I would use .get() when a key might not exist and I want to avoid an error. 
# I would use bracket notation when I know the key exists and need its value.
# 2) This pattern reminds me of SUMIF in Excel because it totals values based on a category. 
# Python is more useful for large datasets because it can automate calculations and process large amounts of data with loops instead of manually creating formulas. 


print("EXERCISE 1")

customer = {
    "name": "Alice",
    "email": "alice@email.com",
    "tier": "gold",
    "ytd_spend": 1500
}

print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])
print(customer)


print("\nEXERCISE 2")

customer["phone"] = "555-123-4567"
print(customer)

customer["tier"] = "platinum"
print(customer)

del customer["email"]
print(customer)


print("\nEXERCISE 3")

print(customer.get("email", "no email on file"))

try:
    print(customer["email"])
except KeyError:
    print("KeyError: email does not exist")


print("\nEXERCISE 4")

for key, value in customer.items():
    print(f"{key}: {value}")

for key in customer:
    print(key)

print("Without .items(), the loop only returns the keys, not the key:value pairs.")


print("\nEXERCISE 5")

tier_discounts = {
    "bronze": 0,
    "silver": 0.05,
    "gold": 0.10,
    "platinum": 0.15
}

discount = tier_discounts.get(customer["tier"], 0)
purchase_price = 200
final_price = purchase_price * (1 - discount)

print("Tier:", customer["tier"])
print("Discount rate:", discount * 100, "%")
print("Final price: $", round(final_price, 2))


print("\nEXERCISE 6")

dict1 = {
    "name": "Alice",
    "tier": "platinum"
}

dict2 = {
    "name": "Bob",
    "tier": "silver"
}

dict3 = {
    "name": "Charlie",
    "tier": "gold"
}

customers = [dict1, dict2, dict3]

for customer in customers:
    discount_rate = tier_discounts.get(customer["tier"], 0)
    discount_amount = 300 * discount_rate
    print(f"{customer['name']}: {customer['tier']} - Discount: ${discount_amount:.2f}")


print("\nEXERCISE 7")

catalog = {
    "Widget A": {
        "price": 9.99,
        "stock": 150
    },
    "Gadget C": {
        "price": 49.99,
        "stock": 8
    }
}

for product, details in catalog.items():
    if details["stock"] < 20:
        print(f"LOW STOCK: {product} - {details['stock']} units remaining")


print("\nEXERCISE 8")

transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200}
]

sales_summary = {}

for transaction in transactions:
    region = transaction["region"]
    amount = transaction["amount"]
    sales_summary[region] = sales_summary.get(region, 0) + amount

for region in sorted(sales_summary):
    print(f"{region}: ${sales_summary[region]}")
