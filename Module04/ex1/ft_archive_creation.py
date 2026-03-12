#!/usr/bin/python3

print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")

file_name = 'new_discovery.txt'

print(f"Initializing new storage unit: {file_name}")
f = open(file_name, 'w')
print("Storage unit created successfully...")
print()

f.write('[ENTRY 001] New quantum algorithm discovered\n')
print("[ENTRY 001] New quantum algorithm discovered")

f.write('[ENTRY 002] Efficiency increased by 347%\n')
print("[ENTRY 002] Efficiency increased by 347%")

f.write('[ENTRY 003] Archived by Data Archivist trainee\n')
print("[ENTRY 003] Archived by Data Archivist trainee")

print()
print("Data inscription complete. Storage unit sealed.")
f.close()
print(f"Archive {file_name} "
      "ready for long-term preservation.")
