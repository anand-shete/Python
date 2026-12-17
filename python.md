## Python Command Line

| Flag | Description                                                                        | Examples                                    |
| ---- | ---------------------------------------------------------------------------------- | ------------------------------------------- |
| `-B` | Python will keep all bytecode in RAM and disables creating `__pycache__` directory | `python -B script.py`                       |
| `-m` | Execute a module as a script                                                       | `python -m pip install requests`            |
| `-c` | Execute short code snippet                                                         | `python -c "import os; print(os.getcwd())"` |
| `-u` | Force unbuffered output                                                            | `python -u script.py`                       |
| `-i` | Opens interactive terminal after code execution (or a crash)                       | `python -i script.py`                       |
