# Pandas Series – Python Examples

import pandas as pd

# 01. Create Series
sales = pd.Series([1000, 2000, 3000])
print("01.\n", sales)

# 02. Custom index
monthly_sales = pd.Series(
    [1000, 2000, 3000],
    index=["Jan", "Feb", "Mar"]
)
print("\n02.\n", monthly_sales)

# 03. Access by label
print("\n03.", monthly_sales["Feb"])

# 04. Access by position
print("\n04.", monthly_sales.iloc[0])

# 05. Series index
print("\n05.", monthly_sales.index)

# 06. Values
print("\n06.", monthly_sales.values)

# 07. Data type
print("\n07.", monthly_sales.dtype)

# 08. Shape
print("\n08.", monthly_sales.shape)

# 09. Size
print("\n09.", monthly_sales.size)

# 10. Name
monthly_sales.name = "Sales"
print("\n10.", monthly_sales.name)

# 11. Total
print("\n11.", monthly_sales.sum())

# 12. Average
print("\n12.", monthly_sales.mean())

# 13. Maximum
print("\n13.", monthly_sales.max())

# 14. Minimum
print("\n14.", monthly_sales.min())

# 15. Vectorized operation
print("\n15.\n", monthly_sales * 2)

# 16. Filtering
print("\n16.\n", monthly_sales[monthly_sales > 1500])

# 17. Missing values
values = pd.Series([10, None, 30])
print("\n17.\n", values)

# 18. Check missing values
print("\n18.\n", values.isna())

# 19. Fill missing values
print("\n19.\n", values.fillna(0))

# 20. Drop missing values
print("\n20.\n", values.dropna())

# 21. String uppercase
names = pd.Series(["ravi", "priya", "arun"])
print("\n21.\n", names.str.upper())

# 22. String lowercase
print("\n22.\n", names.str.lower())

# 23. String length
print("\n23.\n", names.str.len())

# 24. Apply a function
numbers = pd.Series([1, 2, 3])
print("\n24.\n", numbers.apply(lambda x: x * 10))

# 25. Unique values
statuses = pd.Series(["SUCCESS", "FAILED", "SUCCESS"])
print("\n25.", statuses.unique())

# 26. Value counts
print("\n26.\n", statuses.value_counts())

# 27. Sort values
amounts = pd.Series([300, 100, 200])
print("\n27.\n", amounts.sort_values())

# 28. Sort index
print("\n28.\n", monthly_sales.sort_index())

# 29. Convert to dictionary
print("\n29.", monthly_sales.to_dict())

# 30. Sales threshold classification
amounts = pd.Series([500, 1500, 2500])
print(
    "\n30.\n",
    amounts.apply(lambda x: "HIGH" if x > 1000 else "LOW")
)
