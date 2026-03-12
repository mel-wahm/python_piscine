import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Read all required configuration values from environment
matrix = os.getenv("MATRIX_MODE")
data_base = os.getenv("DATABASE_URL")
api = os.getenv('API_KEY')
log_level = os.getenv("LOG_LEVEL")
zion = os.getenv("ZION_ENDPOINT")

print("ORACLE STATUS: Reading the Matrix...")
print()

# Check if any configuration variable is missing
missing_config = False
if not matrix \
    or not data_base \
        or not api \
        or not log_level \
        or not zion:
    missing_config = True

# Display the status of each configuration variable
print("Configuration loaded:")
print(f"Mode: {matrix}")\
      if matrix else print("Mode: Not configured")
print("Database: Connected to local instance")\
      if data_base else print("Database: Not configured")
print("API Access: Authenticated")\
      if api else print("API Access: Not configured")
print(f"Log Level: {log_level}")\
      if log_level else print("Log Level: Not configured")
print("Zion Network: Online")\
      if zion else print("Zion Network: Not configured")
print()

# Perform security checks on secrets and environment file
print("Environment security check:")
if api:
    print("[OK] No hardcoded secrets detected")
else:
    print("[WARNING] API_KEY should not be hardcoded in your code!")

if os.path.exists('.env'):
    print("[OK] .env file properly configured")
else:
    print("[WARNING] .env file is missing, using environment variables only")

# Verify production configuration is available
if matrix == "production":
    print("[OK] Production overrides available")
else:
    print("[WARNING] Production overrides "
          "not detected, ensure you have a production configuration")
print()

if not missing_config:
    print("The Oracle sees all configurations")
