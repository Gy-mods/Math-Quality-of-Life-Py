"""Print the cheatsheet from the command line: python -m mathqol [search word]"""

import sys

from .tools import cheatsheet

cheatsheet(" ".join(sys.argv[1:]))
