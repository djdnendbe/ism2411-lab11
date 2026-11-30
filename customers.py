customers.py
# Reflection 1: I would use .get() when a field may be missing and I want the program to keep going, such as optional contact details. I would use bracket notation when the field is required, and my rule of thumb is to use .get() for optional data and brackets for data the program expects to exist.
# Reflection 2: Building a summary dictionary with a loop reminds me of a PivotTable or SUMIF in Excel because both group rows and add values for each group. Python can be more useful for large datasets because a program can repeat the same steps over many records and can be adapted to handle data from different files.

# Exercise 1:
customer = {
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "tier": "gold",
    "ytd_spend": 1250.00,
}

print("Exercise 1: One customer")
print("Name:", customer["name"])
print("Email:", customer["email"])
print("Tier:", customer["tier"])
print("Year-to-date spend:", customer["ytd_spend"])
print("Whole customer dictionary:", customer)

# Exercise 2:
print("\nExercise 2: Update and add")
customer["phone"] = "555-0101"
print("After adding phone:", customer)

customer["tier"] = "platinum"
print("After updating tier:", customer)

del customer["email"]
print("After deleting email:", customer)

# Exercise 3: Safe lookup
print("\nExercise 3: Safe lookup")
email = customer.get("email", "no email on file")
print("Email from .get():", email)

try:
    print(customer["email"])
except KeyError as error:
    print("Bracket lookup raised KeyError:", error)

# Exercise 4:
print("\nExercise 4: Iterate through key-value pairs")
for key, value in customer.items():
    print(f"{key}: {value}")

# Without .items(), this loop gives each key but not its value.
print("Keys without .items():")
for key in customer:
    print(key)

# Exercise 5:
print("\nExercise 5: Tier discount lookup")
tier_discounts = {
    "bronze": 0,
    "silver": 0.05,
    "gold": 0.10,
    "platinum": 0.15,
}

tier = customer["tier"]
discount_rate = tier_discounts.get(tier, 0)
purchase_price = 200.00
final_price = purchase_price * (1 - discount_rate)
print(f"Tier: {tier}")
print(f"Discount rate: {discount_rate:.0%}")
print(f"Final price on a $200 purchase: ${final_price:.2f}")

# Exercise 6:
print("\nExercise 6: Discounts for a list of customers")
customers = [
    {"name": customer["name"], "tier": customer["tier"]},
    {"name": "Ben Carter", "tier": "bronze"},
    {"name": "Cara Lee", "tier": "silver"},
    {"name": "Diego Ruiz", "tier": "gold"},
]

purchase_price = 300.00
for one_customer in customers:
    rate = tier_discounts.get(one_customer["tier"], 0)
    discount_amount = purchase_price * rate
    print(
        f"{one_customer['name']} ({one_customer['tier']}): "
        f"${discount_amount:.2f} discount on a $300 purchase"
    )

# Exercise 7:
print("\nExercise 7: Low-stock products")
catalog = {
    "Widget A": {"price": 9.99, "stock": 150},
    "Gadget C": {"price": 49.99, "stock": 8},
}

for product_name, details in catalog.items():
    if details["stock"] < 20:
        print(f"LOW STOCK: {product_name} has {details['stock']} in stock")

# Exercise 8:
print("\nExercise 8: Sales by region")
transactions = [
    {"region": "South", "amount": 300},
    {"region": "North", "amount": 150},
    {"region": "South", "amount": 200},
]

sales_by_region = {}
for transaction in transactions:
    region = transaction["region"]
    amount = transaction["amount"]
    sales_by_region[region] = sales_by_region.get(region, 0) + amount

for region in sorted(sales_by_region):
    print(f"{region}: ${sales_by_region[region]:.2f}")
