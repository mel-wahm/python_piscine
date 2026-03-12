import sys
import importlib


# Check if all required packages are installed and collect their versions
def check_dependencies():
    required = ["pandas", "requests", "matplotlib", "numpy"]
    missing = []
    available = {}

    for pkg in required:
        try:
            mod = importlib.import_module(pkg)
            available[pkg] = mod.__version__
        except ImportError:
            missing.append(pkg)

    return available, missing


available, missing = check_dependencies()

# Exit with instructions if any dependencies are missing
if missing:
    print("LOADING STATUS: Missing dependencies detected.")
    print("Messing dependencies:")
    for pkg in missing:
        print(f"-->   {pkg}")
    print("\nInstallation instructions:")
    print("  Using pip   :    pip install -r requirements.txt")
    print("  Using Poetry:    poetry install")
    sys.exit(1)

# Map each package to its functional purpose and display status
goals = {
    "pandas": "Data manipulation ready",
    "requests": "Network access ready",
    "matplotlib": "Visualization ready",
    "numpy": "Numerical operations ready",
}
print("LOADING STATUS: Loading programs...")
print()
print("Checking dependencies:")
for pkg, version in available.items():
    print(f"  [OK] {pkg} ({version}) - {goals[pkg]}")
print()


# Import verified dependencies for use
import pandas as pd  # noqa: E402
import requests as req  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

# Generate random data and create a line chart visualization
np.random.seed(42)
data = np.random.randn(1000)

print("Analyzing Matrix data...")

print("Processing 1000 data points...")

df = pd.DataFrame({'data': data})

plt.plot(df['data'])
plt.xlabel('Index of number')
plt.ylabel('Value of Index')
plt.title('1000 Random numbers')
print("Generating visualization...")
plt.savefig("matrix_analysis.png")


print()
print("Analysis complete!")
print("Results saved to: matrix_analysis.png")
plt.close()
print()


# Fetch posts from API and create a bar chart of posts per user
print("Fetching Matrix network data...")
response = req.get("https://jsonplaceholder.typicode.com/posts")
df_posts = pd.DataFrame(response.json())
counts = df_posts['userId'].value_counts()
print(f"Processing {len(df_posts)} data points...")
plt.bar(counts.index, counts.values)
plt.title("Posts per User")
plt.xlabel("User ID")
plt.ylabel("Number of Posts")
plt.savefig("matrix_posts_analysis.png")
print("Results saved to: matrix_posts_analysis.png")
plt.close()
print()

# Display comparison between pip and Poetry package managers
print('pip vs Poetry:\n'
      'pip    → installs packages globally, no lock file by default\n'
      'Poetry → isolates packages per project, generates poetry.lock\n')
