# S Kishore
# 727823tucy023
# setup_lab.py
"""
Component B: Lab Setup Script
Initializes lab environment and dependencies for metadata extractor.
"""

import os
import sys
import subprocess
from datetime import datetime


def print_header():
    """Print execution header with roll number and timestamp."""
    print("\n" + "=" * 60)
    print("Lab Setup Script")
    print(f"Roll Number: 727823tucy023")
    print(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60 + "\n")


def check_python_version():
    """Verify Python 3.7+ is installed."""
    version = sys.version_info
    print(f"[*] Python Version: {version.major}.{version.minor}.{version.micro}")
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("[-] Python 3.7+ is required")
        return False
    return True


def check_dependencies():
    """Check if required packages are installed."""
    required_packages = ["pathlib", "json", "argparse", "datetime"]
    print(f"\n[*] Checking dependencies...")
    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"  [✓] {package}")
        except ImportError:
            print(f"  [✗] {package}")
            missing.append(package)
    return len(missing) == 0


def setup_directories():
    """Create required project directories."""
    dirs = [
        "code",
        "code/helper_modules",
        "notebooks",
        "screenshots",
        "logs",
        "report",
    ]
    print(f"\n[*] Setting up directories...")
    for d in dirs:
        if not os.path.exists(d):
            os.makedirs(d)
            print(f"  [✓] Created {d}/")
        else:
            print(f"  [✓] {d}/ already exists")
    return True


def create_requirements_file():
    """Create requirements.txt with dependencies."""
    requirements = ["pathlib2>=2.3.5", "Pillow>=9.0.0", "exifread>=2.3.2"]

    print(f"\n[*] Creating requirements.txt...")
    with open("requirements.txt", "w") as f:
        for req in requirements:
            f.write(req + "\n")
    print(f"  [✓] requirements.txt created")
    return True


def main():
    print_header()
    
    if not check_python_version():
        sys.exit(1)
    
    if not check_dependencies():
        print("\n[!] Some dependencies are missing but may not be critical")
    
    setup_directories()
    create_requirements_file()
    
    print(f"\n[+] Lab setup completed successfully!")
    print(f"[+] Ready to run: python run_tool.py")


if __name__ == "__main__":
    main()
