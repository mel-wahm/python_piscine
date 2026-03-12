#!/usr/bin/python3

print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===")
print()

print("CRISIS ALERT: Attempting access to 'lost_archive.txt'...")

try:
    with open('lost_archive.txt', 'r') as f:
        pass
except FileNotFoundError:
    print("RESPONSE: Archive not found in storage matrix")
print("STATUS: Crisis handled, system stable")
print()


print("CRISIS ALERT: Attempting access to 'classified_vault.txt'...")
try:
    with open('classified_vault.txt', 'r') as f:
        pass
except PermissionError:
    print("RESPONSE: Security protocols deny access")
except FileNotFoundError:
    print("RESPONSE: Archive not found in storage matrix")

print("STATUS: Crisis handled, security maintained")
print()


print("ROUTINE ACCESS: Attempting access to 'standard_archive.txt'...")

try:
    with open('standard_archive.txt', 'r') as f:
        archive = f.read()
        print("SUCCESS: Archive recovered - "
              "``Knowledge preserved for humanity''")
except FileNotFoundError:
    print("RESPONSE: Archive not found in storage matrix")

print("STATUS: Normal operations resumed")
print()
print("All crisis scenarios handled successfully. Archives secure.")
