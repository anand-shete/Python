# 🐍 Python

Python is a widely used, high-level programming language known for its simple, English-like syntax and readability.
Created by Guido van Rossum and released in 1991, its multi-purpose nature makes it the language of choice for beginners and experts alike across web development, AI, and automation.

## Documentation

[FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)  
[Configure entrypoint of `pyproject.toml`](https://fastapi.tiangolo.com/tutorial/first-steps/#configure-the-app-entrypoint-in-pyproject-toml)  
[Python basics](https://takeuforward.org/python/python-tutorials-learn-python-for-free-best-resource)

## Python Implementations

Python is a language specification, meaning the language rules can be implemented by different software runtimes

1. **CPython**: Default, standard, and reference implementation of Python. Written in C, it compiles Python code into intermediate bytecode, which is then executed by its virtual machine. It has the highest compatibility with Python packages and C extensions, but uses a **Global Interpreter Lock** (GIL) that limits true multi-core parallel execution.

2. **PyPy**: An alternative implementation focused on speed and high performance. It is written in RPython (Restricted Python) and features a **Just-In-Time** (JIT) compiler. PyPy compiles heavily used sections of code into machine logic on the fly, making it significantly faster than CPython for many long-running tasks.

3. **Jython**: An implementation written in Java that runs on the Java Virtual Machine (JVM). It compiles Python code directly into Java bytecode, allowing Python programs to seamlessly import, use, and extend Java classes and frameworks.

4. **IronPython**: An implementation designed for Microsoft's .NET framework. Written in C#, it integrates natively with .NET libraries and cross-compiles Python code to the Common Language Runtime (CLR) bytecode. Unlike CPython, it lacks a GIL, allowing true multithreading.

## Execution

Python handles Interpretation and Compilation both. Default Python (CPython) code execution is a two step process:

### 1. Compiler

- The compiler checks your syntax. If the syntax is valid, it translates your English-like code into a low-level, platform-independent instruction set called **Bytecode**.
- Python automatically saves this bytecode inside a folder named `__pycache__` as a bytecode `.pyc` (Python Compiled Bytecode) file. This prevents Python from needing to re-compile your script the next time you run it, as long as you haven't changed the code

### 2. Interpreter (Cpython Virtual Machine)

Once the compilation is finished and the bytecode is ready, the compiler hands it over to the **Python Virtual Machine** (PVM), which is the interpreter.

The `.pyc` bytecode cannot be read directly by your computer’s CPU. It is built for the Python Virtual Machine (PVM).
PVM is a big loop that reads the bytecode instructions one line at a time, translates them into native machine code (binary 0s and 1s), and feeds them to your CPU to execute.

## Just In Time (JIT) Compiler

Just-In-Time (JIT) compilation in Python converts Python bytecode into native machine code at runtime. A JIT compiler bridges the gap between interpretation and ahead-of-time (AOT) compilation, monitoring code execution to compile frequently used paths ("hot code") into highly efficient machine instructions on the fly.

## Graphics Interpreter Lock (GIL)

Python Global Interpreter Lock (GIL) is a mutex (mutual-exclusion lock) mechanism used in the default Python interpreter (CPython) that ensures only one thread executes Python bytecode at a time.

> Even if your computer has a multi-core processor, the GIL acts as a single master key—allowing only one thread to run Python code at any given moment, while other threads are forced to wait.

## mypy (linter)

A command-line tool you run like `mypy myfile.py`. It reads your type hints and tells you if you're breaking them.

## Pyright

Microsoft's newer, faster type checker. Also a standalone tool (written in TypeScript). You can run it from the command line `pyright myfile.py`. It's generally faster than mypy and has become the more popular choice lately.

## Pylance

Pylance is a VS Code extension that bundles Pyright inside it, plus adds autocomplete, hover docs, import suggestions, etc. So when you have Pylance installed, you already have Pyright running — you just don't see it as a separate thing, it's baked into your editor's red squiggly lines.
