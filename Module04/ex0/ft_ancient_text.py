#!/usr/bin/python3

print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")

file_name = 'ancient_fragment.txt'

print(f"Accessing Storage Vault: {file_name}")
try:
    f = open(file_name, 'r')

    print("Connection established...\n")
    print("RECOVERED DATA:")

    text = f.read()

    print(text)
    print()

    f.close()
    print("Data recovery complete. Storage unit disconnected.")

except FileNotFoundError:
    print("\nERROR: Storage vault not found. Run data generator first.")
