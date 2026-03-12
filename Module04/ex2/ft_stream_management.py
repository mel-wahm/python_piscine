#!/usr/bin/python3

import sys

sys.stdout.write("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
sys.stdout.write('\n')
inp1 = input("Input Stream active. Enter archivist ID: ")
inp2 = input("Input Stream active. Enter status report: ")
sys.stdout.write('\n')
sys.stdout.write("[STANDARD] Archive status from "
                 f"{inp1}: {inp2}\n")
sys.stderr.write("[ALERT] System diagnostic: Communication"
                 " channels verified\n")
sys.stdout.write("[STANDARD] Data transmission complete\n")
sys.stdout.write('\n')
sys.stdout.write("Three-channel communication test successful.\n")
