"""
`__init__.py` is special Python file used to mark a directory as a Python package
It is executed automtically first time the directory is imported anywhere in code
"""

print("file executed...")



def greet():
    print("hello world")


"""
list named `__all__` inside `__init__.py` explicitly restricts what gets imported if someone uses a star import `from package import *`
"""

__all__ = ["greet"]