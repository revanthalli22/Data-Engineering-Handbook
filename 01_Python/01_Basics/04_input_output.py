
# ============================================================
# PYTHON INPUT AND OUTPUT - COMPLETE REFERENCE EXAMPLES
# ============================================================

print("\n1. BASIC PRINT")

print("Hello Python")
print("Welcome to Data Engineering")


print("\n2. MULTIPLE VALUES")

name = "Revanth"
age = 25
city = "Chennai"

print(name, age, city)


print("\n3. SEP PARAMETER")

print("Python", "SQL", "PySpark", sep=" | ")
print("2026", "12", "03", sep="-")


print("\n4. END PARAMETER")

print("Hello", end=" ")
print("Python")

print("Loading", end="...")
print("Completed")


print("\n5. ESCAPE CHARACTERS")

print("Hello\nPython")
print("Name\tAge\tCity")
print("Revanth\t25\tChennai")
print("C:\\Users\\Revanth")


print("\n6. BASIC USER INPUT")

# Uncomment to test interactively.

# name = input("Enter your name: ")
# print("Welcome", name)


print("\n7. INTEGER INPUT")

# age = int(input("Enter your age: "))
# print("Next year:", age + 1)


print("\n8. FLOAT INPUT")

# salary = float(input("Enter salary: "))
# print("Salary:", salary)


print("\n9. MULTIPLE INPUTS")

# name, city = input("Enter name and city: ").split()
# print(name)
# print(city)


print("\n10. MULTIPLE NUMERIC INPUTS")

# a, b = map(int, input("Enter two numbers: ").split())
# print("Sum:", a + b)


print("\n11. SPLIT METHOD")

text = "Python SQL PySpark"

result = text.split()

print(result)


print("\n12. CUSTOM SPLIT")

text = "Python,SQL,PySpark"

result = text.split(",")

print(result)


print("\n13. F-STRINGS")

employee_name = "Revanth"
employee_age = 25

print(f"Name: {employee_name}, Age: {employee_age}")


print("\n14. CALCULATIONS IN F-STRINGS")

a = 10
b = 20

print(f"Total: {a + b}")


print("\n15. DECIMAL FORMATTING")

price = 1250.5678

print(f"Price: {price:.2f}")


print("\n16. PERCENTAGE FORMATTING")

success_rate = 0.9567

print(f"Success rate: {success_rate:.2%}")


print("\n17. STRING FORMAT METHOD")

name = "Revanth"
age = 25

print("Name: {}, Age: {}".format(name, age))


print("\n18. OUTPUT ALIGNMENT")

print(f"{'Name':<15}{'Salary':>10}")
print(f"{'Revanth':<15}{35000:>10}")


print("\n19. ETL EXECUTION REPORT")

pipeline_name = "SALES_ETL"
source_database = "PostgreSQL"
target_database = "Azure SQL"

extracted_records = 50000
loaded_records = 48000
failed_records = extracted_records - loaded_records

print("\n========== ETL REPORT ==========")

print(f"Pipeline Name: {pipeline_name}")
print(f"Source Database: {source_database}")
print(f"Target Database: {target_database}")

print(f"Extracted Records: {extracted_records}")
print(f"Loaded Records: {loaded_records}")
print(f"Failed Records: {failed_records}")

print("================================")


print("\n20. DYNAMIC PIPELINE REPORT")

# Uncomment to test interactively.

# pipeline_name = input("Pipeline name: ")
# source_table = input("Source table: ")
# record_count = int(input("Records processed: "))

# print("\n========== PIPELINE REPORT ==========")
# print(f"Pipeline: {pipeline_name}")
# print(f"Source Table: {source_table}")
# print(f"Records Processed: {record_count}")
# print("Status: Completed")


print("\n21. PRINT OUTPUT TO FILE")

# This example creates output.txt in the current directory.

# with open("output.txt", "w") as file:
#     print("ETL pipeline completed", file=file)


print("\nINPUT AND OUTPUT EXAMPLES COMPLETED")
