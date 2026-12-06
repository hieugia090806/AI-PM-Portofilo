"""Root conftest: lets `python -m pytest` work from the top folder across all Days.

Day 30 is a package with its own pyproject.toml; when tests are run from this top
folder we add its folder to sys.path so `import taskman` works.
"""
import sys
from pathlib import Path

DAY30 = Path(__file__).parent / "Day30 - Capstone Task Manager"
if str(DAY30) not in sys.path:
    sys.path.insert(0, str(DAY30))
