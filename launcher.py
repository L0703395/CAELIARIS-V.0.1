# launcher.py
import subprocess
import sys

def launch(mode="manual"):
    print(f"\nLaunching Caeliaris in {mode} mode...\n")

    command = [sys.executable, "runtime_shell.py"]
    if mode == "silent":
        command.append("--silent-mode")

    try:
        subprocess.run(command)
    except Exception as e:
        print(f"Failed to launch Caeliaris: {e}")

def main():
    while True:
        print("\nCaeliaris Launcher")
        print("===================")
        print("Select mode:")
        print("1. Manual (interactive CLI)")
        print("2. Silent (internal logic self-loop)")
        print("3. Exit")
        choice = input("\nEnter your choice [1-3]: ").strip()

        if choice == "1":
            launch("manual")
        elif choice == "2":
            launch("silent")
        elif choice == "3":
            print("Exiting Caeliaris launcher. Goodbye.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()