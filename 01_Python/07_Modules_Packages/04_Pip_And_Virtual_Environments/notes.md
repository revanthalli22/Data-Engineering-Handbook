# pip and Python Virtual Environments

## 1. What is pip?

`pip` is Python's package installer. It is commonly used to install and manage third-party Python libraries.

Examples of third-party libraries:
- pandas
- numpy
- requests
- pyspark
- openpyxl

Python's standard library is included with Python. Third-party libraries generally need to be installed separately.

## 2. Check whether pip is available

Run in your terminal:

```powershell
python -m pip --version
```

You can also try:

```powershell
py -m pip --version
```

Using `python -m pip` helps ensure pip runs through the Python interpreter you selected.

## 3. Install a package

Example:

```powershell
python -m pip install pandas
```

Install multiple packages:

```powershell
python -m pip install pandas numpy requests
```

## 4. Check installed packages

```powershell
python -m pip list
```

Show details of a particular package:

```powershell
python -m pip show pandas
```

## 5. Upgrade a package

```powershell
python -m pip install --upgrade pandas
```

## 6. Uninstall a package

```powershell
python -m pip uninstall pandas
```

pip asks for confirmation before uninstalling unless you use the appropriate confirmation option.

## 7. What is a virtual environment?

A **virtual environment** is an isolated Python environment for a particular project.

It allows each project to maintain its own installed packages and versions.

Example:

Project A needs:
- pandas 2.x
- requests 2.x

Project B needs:
- a different pandas version
- another library version

Without isolation, installing or upgrading packages for one project can affect the other project's environment.

Virtual environments help prevent these dependency conflicts.

## 8. Create a virtual environment

From your project directory, run:

```powershell
python -m venv .venv
```

This creates a `.venv` directory.

Example structure:

```text
customer_etl/
    .venv/
    main.py
    requirements.txt
```

The `.venv` directory contains the isolated environment.

## 9. Activate a virtual environment on Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

After activation, the terminal usually shows:

```text
(.venv)
```

If PowerShell blocks the activation script, follow your organization's security rules. On a personal machine, you can use a suitable execution-policy setting for the current process rather than changing the policy globally.

Example for the current PowerShell process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate again.

## 10. Activate on other operating systems

Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

macOS/Linux:

```bash
source .venv/bin/activate
```

## 11. Install packages inside the environment

After activation:

```powershell
python -m pip install pandas
```

The package is installed into the active virtual environment rather than the general Python environment.

## 12. Deactivate the environment

```powershell
deactivate
```

This returns the terminal to its previous Python environment.

## 13. What is requirements.txt?

A `requirements.txt` file records project dependencies.

Example:

```text
pandas
numpy
requests
```

Install dependencies from the file:

```powershell
python -m pip install -r requirements.txt
```

Generate a list of installed packages and versions:

```powershell
python -m pip freeze > requirements.txt
```

Example output:

```text
numpy==2.2.0
pandas==2.2.3
requests==2.32.3
```

Exact versions help reproduce an environment.

Note: `pip freeze` records all installed distributions in the active environment, including transitive dependencies. It may include more packages than your application directly imports.

## 14. Recommended project workflow

For a new Python project:

**Step 1:** Create a project directory.

```powershell
mkdir customer_etl
cd customer_etl
```

**Step 2:** Create a virtual environment.

```powershell
python -m venv .venv
```

**Step 3:** Activate it.

```powershell
.\.venv\Scripts\Activate.ps1
```

**Step 4:** Install required packages.

```powershell
python -m pip install pandas requests
```

**Step 5:** Create your Python files.

```text
customer_etl/
    .venv/
    main.py
    requirements.txt
```

**Step 6:** Save dependencies.

```powershell
python -m pip freeze > requirements.txt
```

**Step 7:** Add `.venv/` to `.gitignore`.

Do not normally commit the virtual environment itself to GitHub. Other developers can recreate it using the dependency file.

## 15. What is `.gitignore`?

`.gitignore` tells Git which files or directories it should normally ignore.

Example:

```text
.venv/
__pycache__/
*.pyc
.env
```

Important:
- `.venv/` contains environment-specific files.
- `__pycache__/` contains Python bytecode cache files.
- `.env` may contain secrets and should not be committed.

Do not commit passwords, API keys, or database credentials.

## 16. pip versus venv

| Feature | pip | venv |
|---|---|---|
| Purpose | Installs packages | Creates isolated environments |
| Main use | Dependency installation | Dependency isolation |
| Example | `pip install pandas` | `python -m venv .venv` |
| Prevents dependency conflicts by itself? | No | Helps isolate dependencies |

They work together: create and activate a virtual environment with `venv`, then install dependencies using `pip`.

## 17. Data Engineering applications

A project might use:

| Library | Common use |
|---|---|
| pandas | Data manipulation |
| numpy | Numerical operations |
| requests | HTTP/API calls |
| pyspark | Distributed data processing |
| openpyxl | Excel file processing |
| sqlalchemy | SQL database connectivity and toolkit |

The libraries needed depend on the project's architecture and requirements.

## 18. Common issues

### `pip is not recognized`

Try:

```powershell
python -m pip --version
```

### `ModuleNotFoundError`

Possible reasons:
- The library is not installed.
- It was installed in a different Python environment.
- The virtual environment is not activated.
- VS Code is using a different interpreter.

### VS Code uses the wrong Python interpreter

Use the Command Palette:

1. Press `Ctrl + Shift + P`.
2. Search for `Python: Select Interpreter`.
3. Select the interpreter inside your project's `.venv` directory.

### Package version conflict

Check installed versions:

```powershell
python -m pip list
```

Inspect a package:

```powershell
python -m pip show pandas
```

Use a project-specific environment and compatible dependency versions.

## 19. Interview questions

**1. What is pip?**

pip is the standard Python package installer used to install and manage third-party packages.

**2. What is a virtual environment?**

An isolated Python environment that maintains project-specific dependencies.

**3. Why use virtual environments?**

To prevent dependency conflicts and keep project environments separate.

**4. What is requirements.txt?**

A text file listing Python dependencies, often with pinned versions.

**5. What does `pip freeze` do?**

It displays installed distributions and their versions in the active environment.

**6. What is the difference between pip and venv?**

pip installs packages; venv creates an isolated environment.

**7. Why should `.venv` not normally be pushed to GitHub?**

It contains local environment files and can be recreated using Python and the project's dependency list.

**8. What is `.gitignore`?**

A file that specifies files and directories Git should ignore.

**9. What causes ModuleNotFoundError after installing a package?**

The package may have been installed into a different Python interpreter or environment from the one running the program.

**10. How do you install dependencies on another machine?**

Create and activate a virtual environment, then run `python -m pip install -r requirements.txt`.
