#!/usr/bin/python3

print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")

print("Initiating secure vault access...")
print("Vault connection established with failsafe protocols\n")
try:
    with open('classified_data.txt', 'r') as f:
        print("SECURE EXTRACTION:")
        text = f.read()
        print(text)
except FileNotFoundError:
    print("The requested file does not exist")
print()
with open('classified_data2.txt', 'w') as f:
    print("SECURE PRESERVATION:")
    archive = "[CLASSIFIED] New security " \
              "protocols archived\n"
    f.write(archive)
    print(archive)

print("Vault automatically sealed upon completion")
print()
print("All vault operations completed with maximum security.")
