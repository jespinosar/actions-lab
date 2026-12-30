"""Print where this program is running."""

import os
import platform

print("Hello from a container!")
print(
    f"python={platform.python_version()} machine={platform.machine()} uid={os.getuid()}"
)
