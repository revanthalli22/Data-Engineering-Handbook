# Python Sets – Executable Examples
# Module: 02_Data_Structures / 03_Sets

print("\n===== 1. CREATING SETS =====")

# Example 1: Create a set
numbers = {10, 20, 30, 40}
print("Numbers:", numbers)

# Example 2: Duplicate values are removed
values = {10, 20, 10, 30, 20}
print("Unique values:", values)

# Example 3: Check the data type
print("Data type:", type(numbers))

# Example 4: Create an empty set
empty_set = set()
print("Empty set:", empty_set)

# Example 5: Convert a list into a set
customer_ids = [101, 102, 101, 103, 102]
unique_ids = set(customer_ids)
print("Unique customer IDs:", unique_ids)

# Example 6: Convert a string into a set
language = "python"
unique_letters = set(language)
print("Unique letters:", unique_letters)


print("\n===== 2. ADDING ELEMENTS =====")

# Example 7: Add one element
numbers = {10, 20, 30}
numbers.add(40)
print("After add:", numbers)

# Example 8: Adding an existing element
numbers.add(20)
print("After adding duplicate:", numbers)

# Example 9: Add multiple elements using update
numbers.update([50, 60, 70])
print("After update:", numbers)

# Example 10: Update using another set
set_a = {1, 2}
set_b = {3, 4}
set_a.update(set_b)
print("Updated set A:", set_a)


print("\n===== 3. REMOVING ELEMENTS =====")

# Example 11: Remove a specific element
numbers = {10, 20, 30, 40}
numbers.remove(20)
print("After remove:", numbers)

# Example 12: Discard an element
numbers.discard(30)
print("After discard:", numbers)

# Example 13: Discard a missing element safely
numbers.discard(100)
print("After discarding missing value:", numbers)

# Example 14: Pop an arbitrary element
numbers = {10, 20, 30}
removed_value = numbers.pop()
print("Popped value:", removed_value)
print("Remaining values:", numbers)

# Example 15: Clear the complete set
numbers.clear()
print("After clear:", numbers)


print("\n===== 4. MEMBERSHIP CHECKING =====")

# Example 16: Check whether an element exists
customer_ids = {101, 102, 103, 104}
print("102 exists:", 102 in customer_ids)
print("200 exists:", 200 in customer_ids)
print("200 does not exist:", 200 not in customer_ids)


print("\n===== 5. SET OPERATIONS =====")

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

# Example 17: Union
print("Union:", set_a | set_b)

# Example 18: Union using a method
print("Union method:", set_a.union(set_b))

# Example 19: Intersection
print("Intersection:", set_a & set_b)

# Example 20: Intersection using a method
print("Intersection method:", set_a.intersection(set_b))

# Example 21: Difference
print("A - B:", set_a - set_b)
print("B - A:", set_b - set_a)

# Example 22: Symmetric difference
print("Symmetric difference:", set_a ^ set_b)


print("\n===== 6. SUBSET, SUPERSET AND DISJOINT =====")

# Example 23: Subset
small_set = {1, 2}
large_set = {1, 2, 3, 4}

print("Is subset:", small_set <= large_set)
print("Using method:", small_set.issubset(large_set))

# Example 24: Proper subset
print("Is proper subset:", small_set < large_set)

# Example 25: Superset
print("Is superset:", large_set >= small_set)
print("Using method:", large_set.issuperset(small_set))

# Example 26: Disjoint sets
first_set = {1, 2, 3}
second_set = {4, 5, 6}

print("Are disjoint:", first_set.isdisjoint(second_set))


print("\n===== 7. BUILT-IN FUNCTIONS =====")

# Example 27: Length, minimum, maximum and sum
numbers = {10, 20, 30, 40}

print("Length:", len(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sum:", sum(numbers))

# Example 28: Sorted returns a list
numbers = {40, 10, 30, 20}
sorted_numbers = sorted(numbers)

print("Sorted:", sorted_numbers)
print("Sorted data type:", type(sorted_numbers))


print("\n===== 8. ITERATING THROUGH A SET =====")

# Example 29: Loop through a set
languages = {"Python", "SQL", "PySpark"}

for language in languages:
    print(language)

# Example 30: Sorted iteration
print("Sorted languages:")

for language in sorted(languages):
    print(language)


print("\n===== 9. FROZENSET =====")

# Example 31: Create an immutable set
fixed_numbers = frozenset([10, 20, 30, 20])

print("Frozenset:", fixed_numbers)
print("Frozenset type:", type(fixed_numbers))

# This would raise AttributeError:
# fixed_numbers.add(40)


print("\n===== 10. DATA ENGINEERING USE CASES =====")

# Example 32: Identify unique customer IDs
source_customer_ids = [101, 102, 101, 103, 102, 104]

unique_customer_ids = set(source_customer_ids)

print("Unique customer IDs:", unique_customer_ids)


# Example 33: Compare source and target columns
source_columns = {
    "customer_id",
    "customer_name",
    "email",
    "city"
}

target_columns = {
    "customer_id",
    "customer_name",
    "email",
    "country"
}

missing_columns = source_columns - target_columns
extra_columns = target_columns - source_columns
common_columns = source_columns & target_columns

print("Missing target columns:", missing_columns)
print("Extra target columns:", extra_columns)
print("Common columns:", common_columns)


# Example 34: Find new records
source_ids = {101, 102, 103, 104}
target_ids = {101, 102, 103}

new_ids = source_ids - target_ids

print("New records:", new_ids)


# Example 35: Find source IDs missing from target
source_ids = {101, 102, 103, 104}
target_ids = {101, 102, 105}

missing_ids = source_ids - target_ids

print("IDs missing from target:", missing_ids)


# Example 36: Compare DEV and PROD tables
dev_tables = {"CUSTOMER", "ORDERS", "PRODUCT"}
prod_tables = {"CUSTOMER", "ORDERS", "PAYMENT"}

missing_in_prod = dev_tables - prod_tables
extra_in_prod = prod_tables - dev_tables

print("Missing in PROD:", missing_in_prod)
print("Extra in PROD:", extra_in_prod)


# Example 37: Check whether a pipeline has already processed an ID
processed_ids = {1001, 1002, 1003}
incoming_id = 1004

if incoming_id not in processed_ids:
    print("Process new record:", incoming_id)
else:
    print("Record already processed:", incoming_id)


# Example 38: Find common customer IDs across two source systems
crm_ids = {101, 102, 103, 104}
erp_ids = {103, 104, 105, 106}

common_customer_ids = crm_ids & erp_ids

print("Common customer IDs:", common_customer_ids)


print("\n===== END OF PYTHON SET EXAMPLES =====")
