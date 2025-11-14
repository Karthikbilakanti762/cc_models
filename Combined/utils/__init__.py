"""
Package marker for the `utils` module inside the Combined model folder.
This allows imports like `from utils.config import ...` when
`model/Combined` is added to `sys.path` by the FastAPI router.
"""

# Expose commonly used utilities at package level if desired.
from .config import *  # noqa: F401,F403
