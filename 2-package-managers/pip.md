## Pip Installs Packages

Pip Installs Packages (pip) is the standard package manager for Python, used to install, update, and manage additional libraries and dependencies that are not included in the standard Python library. It connects directly to the **Python Package Index** (PyPI), a massive online repository where developers share open-source Python code.

## Environment Creation & Management

- Create a virtual environment

```sh
python -m venv <name>
```

> If a virtual environment is not created inside directory, pip will install packages globally.

- Activate the environment

```sh
source ./<name>/bin/activate
```

- Deactivate the Virtual Environment

```sh
deactivate
```

## Local Package Management (Only when Environment is ACTIVE)

- Check which environment pip is pointing to

```sh
pip --version
```

- List all installed packages in the current environment

```sh
pip list
```

- Install a package in currently active virtual environment

```sh
pip install pyttsx3
```

- Show details of a specific package

```sh
pip show <package>
```

- Upgrade an installed package

```sh
pip install --upgrade <package>
```

- Uninstall a package

```sh
pip uninstall <package>
```

## Dependency Files

- Add the installed packages to `requirements.txt`

```sh
pip freeze > requirements.txt
```

- Install all packages from `requirements.txt`

```sh
pip install -r requirements.txt
```
