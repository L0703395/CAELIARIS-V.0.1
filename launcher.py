# launcher.py

import os
import sys

print("\n🧠 Caeliaris Launch Console")
print("----------------------------")
print("1. Run Caeliaris (Manual Mode)")
print("2. Run Caeliaris (Silent Mode)")
print("3. Exit")

choice = input("Select mode: ")

if choice == "1":
    os.system("python runtime_shell.py")
elif choice == "2":
    os.system("python runtime_shell.py --silent-mode")
elif choice == "3":
    sys.exit()
else:
    print("Invalid selection.")
