"""
Filename in python project cannot start with number, cannot contain spaces ` ` or hyphens `-`
"""

import test                 # named import
from test import PI, add    # namespace import
# from . import *             # wildcard import must be avoided

print("imported from a module:", add(4,5))