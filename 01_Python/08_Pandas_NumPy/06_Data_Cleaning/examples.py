# Pandas Data Cleaning – Python Examples

import pandas as pd
import numpy as np

df = pd.DataFrame({
    "customer_id": [101, 102, 102, 104, None],
    "name": [" Ravi ", "PRIYA", "PRIYA", " Arun ", "Meena"],
    "city": ["Chennai", None, None, "Madras", "Mumbai"],
    "amount": [1000, 2000, 2000, -500, 3000],
    "order_date": ["2026-12-01", "2026-12-02", "2026-12-02", "invalid", "2026-12-05"]
})

# 01. Original data
print("01.\n", df)

# 02. Missing-value matrix
print("\n02.\n", df.isna())

# 03. Missing count per column
print("\n03.\n", df.isna().sum())

# 04. Total missing values
print("\n04.", df.isna().sum().sum())

# 05. Remove rows with missing values
print("\n05.\n", df.dropna())

# 06. Remove rows with missing customer ID
print("\n06.\n", df.dropna(subset=["customer_id"]))

# 07. Fill missing city
clean_df = df.copy()
clean_df["city"] = clean_df["city"].fillna("UNKNOWN")
print("\n07.\n", clean_df["city"])

# 08. Fill missing amount with zero
clean_df["amount"] = clean_df["amount"].fillna(0)
print("\n08.\n", clean_df["amount"])

# 09. Remove duplicate rows
print("\n09.\n", df.drop_duplicates())

# 10. Remove duplicates based on customer ID
print("\n10.\n", df.drop_duplicates(subset=["customer_id"]))

# 11. Standardize names
clean_df["name"] = clean_df["name"].str.strip().str.title()
print("\n11.\n", clean_df["name"])

# 12. Standardize city
clean_df["city"] = clean_df["city"].str.strip().str.title()
print("\n12.\n", clean_df["city"])

# 13. Replace city name
clean_df["city"] = clean_df["city"].replace("Madras", "Chennai")
print("\n13.\n", clean_df["city"])

# 14. Convert amount to numeric
clean_df["amount"] = pd.to_numeric(clean_df["amount"], errors="coerce")
print("\n14.\n", clean_df["amount"])

# 15. Convert date to datetime
clean_df["order_date"] = pd.to_datetime(
    clean_df["order_date"],
    errors="coerce"
)
print("\n15.\n", clean_df["order_date"])

# 16. Detect invalid amount
invalid_amount = clean_df[clean_df["amount"] < 0]
print("\n16.\n", invalid_amount)

# 17. Separate valid amounts
valid_amount = clean_df[clean_df["amount"] >= 0]
print("\n17.\n", valid_amount)

# 18. Standardize column names
clean_df.columns = (
    clean_df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
)
print("\n18.", clean_df.columns.tolist())

# 19. Detect duplicate IDs
print("\n19.\n", clean_df["customer_id"].duplicated())

# 20. Count duplicate IDs
print("\n20.", clean_df["customer_id"].duplicated().sum())

# 21. Replace negative amounts with missing values
clean_df.loc[clean_df["amount"] < 0, "amount"] = np.nan
print("\n21.\n", clean_df["amount"])

# 22. Find rows with missing customer ID
print("\n22.\n", clean_df[clean_df["customer_id"].isna()])

# 23. Separate records with valid IDs
valid_records = clean_df[clean_df["customer_id"].notna()]
print("\n23.\n", valid_records)

# 24. Separate records with invalid IDs
invalid_records = clean_df[clean_df["customer_id"].isna()]
print("\n24.\n", invalid_records)

# 25. IQR outlier detection
amounts = pd.Series([10, 12, 13, 14, 15, 100])

q1 = amounts.quantile(0.25)
q3 = amounts.quantile(0.75)
iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outliers = amounts[(amounts < lower) | (amounts > upper)]
print("\n25. Outliers:\n", outliers)

# 26. Clean whitespace from column values
names = pd.Series([" Ravi ", " Priya ", " Arun "])
print("\n26.\n", names.str.strip())

# 27. Replace empty strings with missing values
cities = pd.Series(["Chennai", "", "Mumbai"])
cities = cities.replace("", np.nan)
print("\n27.\n", cities)

# 28. Check data types
print("\n28.\n", clean_df.dtypes)
