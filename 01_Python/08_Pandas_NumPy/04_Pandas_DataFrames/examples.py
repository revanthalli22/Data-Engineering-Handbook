# Pandas DataFrames – Python Examples

import pandas as pd

data = {
    "customer_id": [101, 102, 103, 104],
    "name": ["Ravi", "Priya", "Arun", "Kiran"],
    "city": ["Chennai", "Bangalore", "Hyderabad", "Chennai"],
    "amount": [1000, 2000, 1500, 3000]
}

df = pd.DataFrame(data)

# 01. Create DataFrame
print("01.\n", df)

# 02. First rows
print("\n02.\n", df.head(2))

# 03. Last rows
print("\n03.\n", df.tail(2))

# 04. Shape
print("\n04.", df.shape)

# 05. Columns
print("\n05.", df.columns.tolist())

# 06. Data types
print("\n06.\n", df.dtypes)

# 07. Information
print("\n07.")
df.info()

# 08. Statistical summary
print("\n08.\n", df.describe())

# 09. Select one column
print("\n09.\n", df["name"])

# 10. Select multiple columns
print("\n10.\n", df[["name", "amount"]])

# 11. Add a column
df["country"] = "India"
print("\n11.\n", df)

# 12. Update a column
df["city"] = df["city"].str.upper()
print("\n12.\n", df)

# 13. Rename column
df = df.rename(columns={"name": "customer_name"})
print("\n13.", df.columns.tolist())

# 14. Drop a column
df = df.drop(columns=["country"])
print("\n14.", df.columns.tolist())

# 15. Add a row
df.loc[len(df)] = [105, "Meena", "CHENNAI", 2500]
print("\n15.\n", df)

# 16. Remove a row
df = df.drop(index=0)
print("\n16.\n", df)

# 17. Sort by amount
print("\n17.\n", df.sort_values("amount"))

# 18. Reset index
df = df.reset_index(drop=True)
print("\n18.\n", df)

# 19. Create DataFrame from list of dictionaries
records = [
    {"id": 1, "status": "SUCCESS"},
    {"id": 2, "status": "FAILED"}
]
df2 = pd.DataFrame(records)
print("\n19.\n", df2)

# 20. Missing-value summary
df3 = pd.DataFrame({
    "id": [1, 2, 3],
    "city": ["Chennai", None, "Mumbai"]
})
print("\n20.\n", df3.isna().sum())

# 21. Fill missing values
print("\n21.\n", df3.fillna({"city": "UNKNOWN"}))

# 22. Change data type
df4 = pd.DataFrame({"amount": ["100", "200"]})
df4["amount"] = df4["amount"].astype(int)
print("\n22.\n", df4.dtypes)

# 23. Create date column
df5 = pd.DataFrame({"date": ["2026-12-01", "2026-12-02"]})
df5["date"] = pd.to_datetime(df5["date"])
print("\n23.\n", df5.dtypes)

# 24. Export to CSV (uncomment to create file)
# df.to_csv("customers_output.csv", index=False)

# 25. Export to JSON (uncomment to create file)
# df.to_json("customers_output.json", orient="records", indent=2)

# 26. Export to Excel (requires openpyxl)
# df.to_excel("customers_output.xlsx", index=False)

# 27. Count rows
print("\n27. Rows:", len(df))

# 28. Check duplicate rows
print("\n28.\n", df.duplicated())

# 29. Remove duplicate rows
print("\n29.\n", df.drop_duplicates())

# 30. Random sample
print("\n30.\n", df.sample(n=2, random_state=42))
