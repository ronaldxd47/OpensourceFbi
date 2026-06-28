#!/usr/bin/env python3
"""Zero-Day Hunter Launcher"""

import subprocess
import sys
import os

def check_permissions():
    """Check for proper authorization"""
    print("""
⚠️  WARNING ⚠️
    
This tool is for AUTHORIZED security testing only.
You must have written permission from the target owner.

By continuing, you confirm:
1. You own the target system OR have explicit permission
2. You understand unauthorized testing is ILLEGAL
3. You accept full legal responsibility for your actions
    """)
    
    response = input("\nDo you have authorization? (yes/no): ")
    if response.lower() != 'yes':
        print("Exiting. Get proper authorization first!")
        sys.exit(1)

def main():
    check_permissions()
    
    # Install requirements
    print("\nInstalling dependencies...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    
    # Run scanner
    print("\nLaunching Zero-Day Hunter...\n")
    os.system(f"{sys.executable} core/engine.py {' '.join(sys.argv[1:])}")

if __name__ == "__main__":
    main()