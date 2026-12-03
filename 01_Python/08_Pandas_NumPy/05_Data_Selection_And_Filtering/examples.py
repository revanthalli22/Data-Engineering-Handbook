# Data Selection and Filtering – Python Examples

import pandas as pd

df = pd.DataFrame({
    "customer_id": [101, 102, 103, 104, 105],
    "customer_name": ["Ravi", "Priya", "Arun", "Kiran", "Meena"],
    "city": ["Chennai", "Bangalore", "Chennai", "Hyderabad", "Mumbai"],
    "amount": [1000, 5000, 3000, 7000, 2000],
    "status": ["SUCCESS", "FAILED", "SUCCESS", "SUCCESS", "FAILED"]
})

# 01. Select one column
print("01.\n", df["customer_name"])

# 02. Select multiple columns
print("\n02.\n", df[["customer_name", "amount"]])

# 03. Select first row using loc
print("\n03.\n", df.loc[0])

# 04. Select a particular value using loc
print("\n04.", df.loc[0, "customer_name"])

# 05. Select rows by position
print("\n05.\n", df.iloc[0:3])

# 06. Select a value by position
print("\n06.", df.iloc[0, 1])

# 07. Select first two columns
print("\n07.\n", df.iloc[:, 0:2])

# 08. Filter amount greater than 3000
print("\n08.\n", df[df["amount"] > 3000])

# 09. Filter successful records
print("\n09.\n", df[df["status"] == "SUCCESS"])

# 10. Filter failed records
print("\n10.\n", df[df["status"] == "FAILED"])

# 11. AND condition
print(
    "\n11.\n",
    df[(df["city"] == "Chennai") & (df["amount"] > 2000)]
)

# 12. OR condition
print(
    "\n12.\n",
    df[(df["city"] == "Chennai") | (df["city"] == "Mumbai")]
)

# 13. NOT condition
print("\n13.\n", df[~(df["status"] == "FAILED")])

# 14. isin
print("\n14.\n", df[df["city"].isin(["Chennai", "Mumbai"])])

# 15. between
print("\n15.\n", df[df["amount"].between(2000, 5000)])

# 16. Text contains
print(
    "\n16.\n",
    df[df["customer_name"].str.contains("ra", case=False, na=False)]
)

# 17. Starts with
print("\n17.\n", df[df["customer_name"].str.startswith("R")])

# 18. Filter using query
print("\n18.\n", df.query("amount > 3000"))

# 19. Query using variable
minimum = 3000
print("\n19.\n", df.query("amount >= @minimum"))

# 20. Sort descending
print("\n20.\n", df.sort_values("amount", ascending=False))

# 21. Filter and sort
print(
    "\n21.\n",
    df[df["status"] == "SUCCESS"].sort_values("amount", ascending=False)
)

# 22. Date filtering
date_df = pd.DataFrame({
    "order_date": pd.to_datetime([
        "2026-12-01", "2026-12-02", "2026-12-03"
    ]),
    "amount": [100, 200, 300]
})
print("\n22.\n", date_df[date_df["order_date"] >= "2026-12-02"])

# 23. Missing values
missing_df = pd.DataFrame({
    "id": [1, 2, 3],
    "city": ["Chennai", None, "Mumbai"]
})
print("\n23.\n", missing_df[missing_df["city"].isna()])

# 24. Non-missing values
print("\n24.\n", missing_df[missing_df["city"].notna()])

# 25. Select rows and columns with loc
print("\n25.\n", df.loc[df["amount"] > 3000, ["customer_name", "amount"]])

# 26. Select rows and columns with iloc
print("\n26.\n", df.iloc[0:3, 0:3])

# 27. Filter values greater than or equal to average
average_amount = df["amount"].mean()
print("\n27.\n", df[df["amount"] >= average_amount])

# 28. Find high-value successful transactions
print(
    "\n28.\n",
    df[(df["amount"] >= 3000) & (df["status"] == "SUCCESS")]
)
