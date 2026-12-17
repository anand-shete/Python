## Hidden variable `__name__`

Python secretly creates a hidden variable `__name__` and updates value based on how file was executed.

1. Run the file directly

```sh
python calculator.py
```

Python sets `__name__` variable in `calculator.py` to `__main__`

2. `calculator.py` imported inside `app.py`

```sh
python main.py
```

- Python sets `__name__` to `calculator` in `calculator.py`
- Python sets `__name__` to `__main__` in `main.py`

> `__name__` variable is different for each and every file

> `__name__` is `__main__` only in the specific file that is entry point of execution
