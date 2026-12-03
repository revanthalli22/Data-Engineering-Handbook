# pip and Virtual Environments – Practice Solutions

## Q1. What is pip?

**Answer:** pip is the Python package installer. It installs and manages third-party Python libraries.

## Q2. Write the command to check the pip version.

```powershell
python -m pip --version
```

Output: The installed pip version and its location.

## Q3. Write the command to install pandas.

```powershell
python -m pip install pandas
```

Output: pip downloads and installs pandas and its required dependencies, unless already satisfied.

## Q4. How do you install pandas, NumPy, and requests together?

```powershell
python -m pip install pandas numpy requests
```

Output: The packages are installed into the active Python environment.

## Q5. How do you list installed packages?

```powershell
python -m pip list
```

Output: A list of installed packages and their versions.

## Q6. How do you uninstall a package?

```powershell
python -m pip uninstall pandas
```

Output: pip prompts for confirmation and uninstalls pandas if confirmed.

## Q7. What is a virtual environment?

**Answer:** A virtual environment is an isolated Python environment that maintains separate project dependencies.

## Q8. Create a virtual environment named `.venv` on Windows.

```powershell
python -m venv .venv
```

Output: A `.venv` directory is created in the current project directory.

## Q9. Activate the virtual environment in PowerShell.

```powershell
.\.venv\Scripts\Activate.ps1
```

Output: The terminal prompt normally displays `(.venv)`.

## Q10. Deactivate the virtual environment.

```powershell
deactivate
```

Output: The active virtual environment is deactivated.

## Q11. Generate requirements.txt.

```powershell
python -m pip freeze > requirements.txt
```

Output: A `requirements.txt` file is created or overwritten with installed package versions.

## Q12. Install packages from requirements.txt.

```powershell
python -m pip install -r requirements.txt
```

Output: pip installs the dependencies listed in the file.

## Q13. What is the purpose of `.gitignore`?

**Answer:** It tells Git which files and directories should normally be ignored.

Example:

```text
.venv/
__pycache__/
*.pyc
.env
```

## Q14. Why should we not commit the `.venv` folder to GitHub?

**Answer:** The virtual environment contains machine-specific files and installed dependencies. It can be recreated using the dependency list.

## Q15. Check whether Python is running inside a virtual environment.

```python
import sys

print(sys.prefix != sys.base_prefix)
```

Output:
```text
True
```

The exact result depends on whether the program is running inside a virtual environment.

## Q16. Display the Python executable location.

```python
import sys

print(sys.executable)
```

Output: The path to the Python executable currently running the script.

## Q17. Check whether pandas is installed.

```python
from importlib.metadata import version, PackageNotFoundError

try:
    print(version("pandas"))
except PackageNotFoundError:
    print("Pandas is not installed")
```

Output: The installed pandas version, or `Pandas is not installed`.

## Q18. What causes ModuleNotFoundError after installing pandas?

**Answer:** Commonly, pandas was installed in a different Python environment from the one executing the script.

Check the active interpreter:

```python
import sys

print(sys.executable)
```

## Q19. Explain pip versus venv.

**Answer:**

- `pip` installs Python packages.
- `venv` creates isolated Python environments.

## Q20. Write the complete environment setup commands for a new Windows project.

```powershell
mkdir customer_etl
cd customer_etl

python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install pandas requests

python -m pip freeze > requirements.txt
```

Output: A project directory with an activated virtual environment, installed dependencies, and a generated dependency file.

## Q21. Create a dependency list in Python.

```python
dependencies = ["pandas", "numpy", "requests"]

for package in dependencies:
    print(package)
```

Output:
```text
pandas
numpy
requests
```

## Q22. Find missing dependencies from a required package list.

```python
installed = ["pandas", "numpy"]
required = ["pandas", "numpy", "requests"]

missing = [
    package
    for package in required
    if package not in installed
]

print(missing)
```

Output:
```text
['requests']
```

## Q23. Why is `python -m pip` often preferable to running `pip` directly?

**Answer:** It runs pip through the selected Python interpreter, reducing the risk of installing packages into a different Python environment.

## Q24. What is the difference between `pip list` and `pip freeze`?

**Answer:**

- `pip list` displays installed packages in a human-readable listing.
- `pip freeze` outputs installed distribution requirements, commonly in a format suitable for a requirements file.

## Q25. A package is installed but VS Code cannot import it. What should you check?

**Answer:**

1. Check which Python interpreter VS Code selected.
2. Activate the intended virtual environment.
3. Install the package using that environment's Python.
4. Verify the package with `python -m pip show package_name`.
5. Run the script using the same interpreter.
