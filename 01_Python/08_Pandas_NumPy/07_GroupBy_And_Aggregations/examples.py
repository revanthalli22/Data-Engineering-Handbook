# Pandas GroupBy and Aggregations – Python Examples

import pandas as pd

df = pd.DataFrame({
    "city": ["Chennai", "Mumbai", "Chennai", "Mumbai", "Delhi"],
    "category": ["Electronics", "Electronics", "Clothing", "Clothing", "Electronics"],
    "sales": [1000, 2000, 1500, 2500, 3000],
    "order_id": [1, 2, 3, 4, 5],
    "status": ["SUCCESS", "SUCCESS", "FAILED", "SUCCESS", "FAILED"]
})

# 01. Group by city
print("01.\n", df.groupby("city")["sales"].sum())

# 02. Group by category
print("\n02.\n", df.groupby("category")["sales"].sum())

# 03. Total sales
print("\n03.\n", df["sales"].sum())

# 04. Average sales by city
print("\n04.\n", df.groupby("city")["sales"].mean())

# 05. Maximum sales by city
print("\n05.\n", df.groupby("city")["sales"].max())

# 06. Minimum sales by city
print("\n06.\n", df.groupby("city")["sales"].min())

# 07. Count transactions by city
print("\n07.\n", df.groupby("city")["order_id"].count())

# 08. Count rows by city
print("\n08.\n", df.groupby("city").size())

# 09. Group by two columns
print(
    "\n09.\n",
    df.groupby(["city", "category"])["sales"].sum()
)

# 10. Multiple aggregations
print(
    "\n10.\n",
    df.groupby("city")["sales"].agg(["sum", "mean", "count"])
)

# 11. Named aggregation
print(
    "\n11.\n",
    df.groupby("city").agg(
        total_sales=("sales", "sum"),
        average_sales=("sales", "mean"),
        transaction_count=("order_id", "count")
    )
)

# 12. Group using dictionary
print(
    "\n12.\n",
    df.groupby("city").agg({
        "sales": "sum",
        "order_id": "count"
    })
)

# 13. Reset index
result = df.groupby("city")["sales"].sum().reset_index()
print("\n13.\n", result)

# 14. Unique categories by city
print("\n14.\n", df.groupby("city")["category"].nunique())

# 15. Count statuses
print("\n15.\n", df.groupby("status").size())

# 16. Sales by city and status
print(
    "\n16.\n",
    df.groupby(["city", "status"])["sales"].sum()
)

# 17. Transform: city total on each row
df["city_total"] = df.groupby("city")["sales"].transform("sum")
print("\n17.\n", df[["city", "sales", "city_total"]])

# 18. Transform: city average on each row
df["city_average"] = df.groupby("city")["sales"].transform("mean")
print("\n18.\n", df[["city", "sales", "city_average"]])

# 19. Filter groups with total sales above 3000
filtered = df.groupby("city").filter(
    lambda group: group["sales"].sum() > 3000
)
print("\n19.\n", filtered[["city", "sales"]])

# 20. Sort grouped results
result = df.groupby("city")["sales"].sum().sort_values(ascending=False)
print("\n20.\n", result)

# 21. Group by status and category
print(
    "\n21.\n",
    df.groupby(["status", "category"])["sales"].sum()
)

# 22. Find highest sales by category
print("\n22.\n", df.groupby("category")["sales"].max())

# 23. Group and count unique customers
customer_df = pd.DataFrame({
    "city": ["Chennai", "Chennai", "Mumbai"],
    "customer_id": [101, 102, 101]
})
print("\n23.\n", customer_df.groupby("city")["customer_id"].nunique())

# 24. Include missing group keys
missing_df = pd.DataFrame({
    "city": ["Chennai", None, "Chennai"],
    "sales": [100, 200, 300]
})
print(
    "\n24.\n",
    missing_df.groupby("city", dropna=False)["sales"].sum()
)

# 25. Pipeline status aggregation
pipeline_df = pd.DataFrame({
    "pipeline": ["Sales", "Sales", "Inventory", "Inventory"],
    "status": ["SUCCESS", "FAILED", "SUCCESS", "SUCCESS"],
    "records": [1000, 200, 1500, 500]
})
print(
    "\n25.\n",
    pipeline_df.groupby(["pipeline", "status"]).agg(
        total_records=("records", "sum"),
        runs=("status", "count")
    )
)
