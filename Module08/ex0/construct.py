import sys
import os
import site

# Store current and base Python prefixes to detect virtual environment
prefix = sys.prefix
base_prefix = sys.base_prefix

# Check if NOT inside a virtual environment
if base_prefix == prefix:
    print()
    print("MATRIX STATUS: You're still plugged in")
    print()

    # Display current Python info and warn about global environment
    print("Current Python:", sys.executable)
    print("Virtual Environment: None detected")
    print()

    print("WARNING: You're in the global environment!\n"
          "The machines can see everything you install.")
    print()

    # Show instructions to create and activate a virtual environment
    print("To enter the construct, run:\n"
          "python -m venv matrix_env\n"
          "source matrix_env/bin/activate # On Unix\n"
          "matrix_env\n"
          "Scripts\n"
          "activate # On Windows")
    print()

    print("Then run this program again.")
    print()

# User IS inside a virtual environment
else:
    print()
    print("MATRIX STATUS: Welcome to the construct")
    print()

    print("Current Python:", sys.executable)

    # Retrieve and display virtual environment details
    envpath = os.environ.get("VIRTUAL_ENV")
    folder_name = os.path.basename(envpath)
    print("Virtual Environment:", folder_name)
    print("Environment Path:", envpath)
    print()

    print("SUCCESS: You're in an isolated environment!\n"
          "Safe to install packages without affecting\n"
          "the global system.")
    print()

    # Show the site-packages installation path
    print("Package installation path:")
    paths = site.getsitepackages()
    for path in paths:
        if "site-packages" in path:
            print(path)
