# Pandas Data Transformation – Python Examples

import pandas as pd

customers = pd.DataFrame({
    "customer_id": [101, 102, 103],
    "name": ["ravi", "priya", "arun"],
    "city": ["Chennai", "Mumbai", "Chennai"]
})

orders = pd.DataFrame({
    "order_id": [1, 2, 3],
    "customer_id": [101, 102, 101],
    "quantity": [2, 3, 1],
    "unit_price": [500, 1000, 200]
})

# 01. Create a calculated column
orders["total_amount"] = orders["quantity"] * orders["unit_price"]
print("01.\n", orders)

# 02. Convert names to uppercase
customers["name"] = customers["name"].str.upper()
print("\n02.\n", customers)

# 03. Create a category using apply
orders["category"] = orders["total_amount"].apply(
    lambda x: "HIGH" if x > 500 else "LOW"
)
print("\n03.\n", orders)

# 04. Map city codes
customers["city_code"] = customers["city"].map({
    "Chennai": "CHN",
    "Mumbai": "MUM"
})
print("\n04.\n", customers)

# 05. Replace status codes
df = pd.DataFrame({"status": ["S", "F", "S"]})
df["status"] = df["status"].replace({
    "S": "SUCCESS",
    "F": "FAILED"
})
print("\n05.\n", df)

# 06. Use where
amounts = pd.Series([100, -50, 200])
print("\n06.\n", amounts.where(amounts > 0, 0))

# 07. Use mask
print("\n07.\n", amounts.mask(amounts < 0, 0))

# 08. Inner merge
inner = pd.merge(customers, orders, on="customer_id", how="inner")
print("\n08.\n", inner)

# 09. Left merge
left = pd.merge(customers, orders, on="customer_id", how="left")
print("\n09.\n", left)

# 10. Right merge
right = pd.merge(customers, orders, on="customer_id", how="right")
print("\n10.\n", right)

# 11. Outer merge
outer = pd.merge(customers, orders, on="customer_id", how="outer")
print("\n11.\n", outer)

# 12. Merge indicator
indicator = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="outer",
    indicator=True
)
print("\n12.\n", indicator[["customer_id", "_merge"]])

# 13. Concatenate rows
df1 = pd.DataFrame({"id": [1, 2]})
df2 = pd.DataFrame({"id": [3, 4]})
print("\n13.\n", pd.concat([df1, df2], ignore_index=True))

# 14. Concatenate columns
left_df = pd.DataFrame({"name": ["Ravi", "Priya"]})
right_df = pd.DataFrame({"city": ["Chennai", "Mumbai"]})
print("\n14.\n", pd.concat([left_df, right_df], axis=1))

# 15. Pivot table
sales = pd.DataFrame({
    "city": ["Chennai", "Chennai", "Mumbai", "Mumbai"],
    "category": ["A", "B", "A", "B"],
    "amount": [100, 200, 300, 400]
})
print(
    "\n15.\n",
    pd.pivot_table(
        sales,
        index="city",
        columns="category",
        values="amount",
        aggfunc="sum"
    )
)

# 16. Melt wide to long
wide = pd.DataFrame({
    "customer_id": [101, 102],
    "Jan": [100, 200],
    "Feb": [150, 250]
})
long = pd.melt(
    wide,
    id_vars=["customer_id"],
    var_name="month",
    value_name="sales"
)
print("\n16.\n", long)

# 17. Rename columns
print("\n17.\n", customers.rename(columns={"name": "customer_name"}))

# 18. Reorder columns
print("\n18.\n", customers[["customer_id", "city", "name"]])

# 19. Create a derived tax column
orders["tax"] = orders["total_amount"] * 0.18
print("\n19.\n", orders[["order_id", "total_amount", "tax"]])

# 20. Calculate amount including tax
orders["amount_with_tax"] = orders["total_amount"] + orders["tax"]
print("\n20.\n", orders[["order_id", "amount_with_tax"]])

# 21. Join a customer and order dataset
joined = customers.merge(orders, on="customer_id", how="left")
print("\n21.\n", joined)

# 22. Find unmatched customers
unmatched = customers[
    ~customers["customer_id"].isin(orders["customer_id"])
]
print("\n22.\n", unmatched)

# 23. Standardize column names
sample = pd.DataFrame(columns=["Customer ID", "Order Date"])
sample.columns = (
    sample.columns.str.lower().str.replace(" ", "_")
)
print("\n23.", sample.columns.tolist())

# 24. Calculate total by customer
customer_totals = orders.groupby("customer_id")["total_amount"].sum().reset_index()
print("\n24.\n", customer_totals)

# 25. Create a final target-style dataset
final_df = customers.merge(customer_totals, on="customer_id", how="left")
final_df["total_amount"] = final_df["total_amount"].fillna(0)
print("\n25.\n", final_df)
