# ==========================================
# PYTHON VARIABLES - EXAMPLES
# ==========================================

# 1. Basic variable assignment
name = "Revanth"
age = 25
salary = 35000.50

print("Basic Variables")
print(name)
print(age)
print(salary)


# 2. Reassignment
records = 1000
print("Initial records:", records)

records = 2500
print("Updated records:", records)


# 3. Dynamic typing
value = 100
print(value, type(value))

value = "Python"
print(value, type(value))


# 4. Multiple assignment
employee_name, department, city = "Revanth", "Data Engineering", "Chennai"

print(employee_name)
print(department)
print(city)


# 5. Same value assignment
a = b = c = 100

print(a, b, c)


# 6. Variable unpacking
employee = ("Revanth", 25, "Data Engineering")

name, age, department = employee

print(name)
print(age)
print(department)


# 7. Updating variables
total_records = 1000
total_records = total_records + 500

print("Total records:", total_records)


# 8. Augmented assignment
loaded_records = 1000

loaded_records += 500

print("Loaded records:", loaded_records)


# 9. Constants
MAX_RETRIES = 3
DATABASE_NAME = "customer_db"

print(MAX_RETRIES)
print(DATABASE_NAME)


# 10. Data Engineering example
source_database = "PostgreSQL"
target_database = "Azure SQL"

extracted_records = 50000
loaded_records = 48000
failed_records = 2000

pipeline_status = "Completed"

print("\n========== ETL REPORT ==========")
print("Source:", source_database)
print("Target:", target_database)
print("Extracted:", extracted_records)
print("Loaded:", loaded_records)
print("Failed:", failed_records)
print("Status:", pipeline_status)
print("================================")
