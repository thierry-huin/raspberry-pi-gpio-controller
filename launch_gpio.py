#!/usr/bin/env python3
"""
Launcher for GPIO Controller
Executes the main program with sudo privileges
"""
import os
import sys
import subprocess

def main():
    # Get the directory where this launcher is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    python_script = os.path.join(script_dir, "src", "opto_i2c.py")
    
    # Check if Python script exists
    if os.path.exists(python_script):
        cmd = ["sudo", "python3", python_script]
    else:
        print(f"Error: No se encontró el programa en {python_script}")
        input("Presiona Enter para salir...")
        sys.exit(1)
    
    # Execute with sudo
    try:
        subprocess.run(cmd)
    except Exception as e:
        print(f"Error al ejecutar: {e}")
        input("Presiona Enter para salir...")
        sys.exit(1)

if __name__ == "__main__":
    main()
