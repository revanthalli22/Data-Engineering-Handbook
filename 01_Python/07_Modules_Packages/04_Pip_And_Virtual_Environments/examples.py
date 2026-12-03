# pip and Virtual Environments – Python Examples

# IMPORTANT:
# This file demonstrates package-management concepts.
# Run terminal commands separately in PowerShell.
# The commands below are comments so this file can run normally.


# 01. Check pip version
# PowerShell:
# python -m pip --version


# 02. Install pandas
# PowerShell:
# python -m pip install pandas


# 03. Install multiple packages
# PowerShell:
# python -m pip install pandas numpy requests


# 04. List installed packages
# PowerShell:
# python -m pip list


# 05. Show package information
# PowerShell:
# python -m pip show pandas


# 06. Upgrade a package
# PowerShell:
# python -m pip install --upgrade pandas


# 07. Uninstall a package
# PowerShell:
# python -m pip uninstall pandas


# 08. Create a virtual environment
# PowerShell:
# python -m venv .venv


# 09. Activate on Windows PowerShell
# PowerShell:
# .\.venv\Scripts\Activate.ps1


# 10. Deactivate virtual environment
# PowerShell:
# deactivate


# 11. Install packages inside active environment
# PowerShell:
# python -m pip install pandas requests


# 12. Generate requirements.txt
# PowerShell:
# python -m pip freeze > requirements.txt


# 13. Install from requirements.txt
# PowerShell:
# python -m pip install -r requirements.txt


# 14. Example requirements.txt content:
#
# pandas==2.2.3
# numpy==2.2.0
# requests==2.32.3


# 15. Example .gitignore content:
#
# .venv/
# __pycache__/
# *.pyc
# .env


# 16. Check the active Python executable
import sys

print("16. Python executable:")
print(sys.executable)


# 17. Check the Python version
print("\n17. Python version:")
print(sys.version)


# 18. Check whether pandas is installed
try:
    import pandas as pd

    print("\n18. Pandas version:", pd.__version__)

except ModuleNotFoundError:
    print("\n18. Pandas is not installed in this environment.")


# 19. Check whether NumPy is installed
try:
    import numpy as np

    print("\n19. NumPy version:", np.__version__)

except ModuleNotFoundError:
    print("\n19. NumPy is not installed in this environment.")


# 20. Demonstrate project dependency information
project_dependencies = [
    "pandas",
    "numpy",
    "requests"
]

print("\n20. Project dependencies:")

for dependency in project_dependencies:
    print(dependency)


# 21. Demonstrate a simple package version check
from importlib.metadata import version, PackageNotFoundError

try:
    pandas_version = version("pandas")
    print("\n21. Installed pandas version:", pandas_version)

except PackageNotFoundError:
    print("\n21. Pandas distribution not found.")


# 22. Demonstrate a dependency list
required_packages = {
    "pandas": "Data manipulation",
    "requests": "API communication",
    "numpy": "Numerical operations"
}

print("\n22. Dependency descriptions:")

for package, purpose in required_packages.items():
    print(f"{package}: {purpose}")


# 23. Display whether Python is running in a virtual environment
in_virtual_environment = (
    sys.prefix != sys.base_prefix
)

print("\n23. Running in virtual environment:", in_virtual_environment)


# 24. Display virtual environment location
print("\n24. Active environment path:")
print(sys.prefix)


# 25. Example dependency validation
def validate_dependencies(installed, required):
    missing = [
        package
        for package in required
        if package not in installed
    ]

    return missing


installed_packages = ["pandas", "numpy"]

required_packages = ["pandas", "numpy", "requests"]

print(
    "\n25. Missing dependencies:",
    validate_dependencies(installed_packages, required_packages)
)


# 26. Example project environment information
project_info = {
    "project": "Customer ETL",
    "python_version": sys.version.split()[0],
    "virtual_environment": in_virtual_environment
}

print("\n26. Project environment:")
print(project_info)


# 27. Example dependency file generation
dependencies = [
    "pandas==2.2.3",
    "numpy==2.2.0",
    "requests==2.32.3"
]

print("\n27. Example requirements.txt content:")

for dependency in dependencies:
    print(dependency)


# 28. Example environment setup checklist
setup_steps = [
    "Create project directory",
    "Create virtual environment",
    "Activate virtual environment",
    "Install dependencies",
    "Create requirements.txt",
    "Configure .gitignore"
]

print("\n28. Environment setup checklist:")

for number, step in enumerate(setup_steps, start=1):
    print(f"{number}. {step}")
