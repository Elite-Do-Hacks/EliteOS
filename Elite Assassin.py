import subprocess
import os

def terminate_process(process_name):
    try:
        # The /f /im flags are specific to Windows taskkill
        subprocess.run(['taskkill', '/f', '/im', process_name], check=True)
        print(f"{process_name} has been eliminated successfully.")
    except subprocess.CalledProcessError:
        print(f"Failed to eliminate {process_name}. It might not be running.")

if __name__ == "__main__":
    print("--- EliteOS Task Eliminator ---")
    terminate_process("EliteOS.exe")
    input("Press Enter to exit...")