"""
Developer Onboarding Setup Checker
Checks if Python development environment is properly configured.
"""

import sys
import importlib.metadata
import requests
import argparse
import shutil
import time


MIN_PYTHON = (3, 10)


def check_python_version():
    
    """Check if Python version is >= 3.10."""
    version = sys.version_info
    if version >= MIN_PYTHON:
        return True, f"{version.major}.{version.minor}.{version.micro}"
    return False, f"{version.major}.{version.minor}.{version.micro}"

def check_virtual_environment():
    """Check if script is running inside a virtual environment."""
    return sys.base_prefix != sys.prefix

def check_package_installed(package_name):
    """Check if a specific package is installed and return version."""
    try:
        version = importlib.metadata.version(package_name)
        return True, version
    except importlib.metadata.PackageNotFoundError:
        return False, None

def check_internet_connection():
    """Check internet connectivity using a public URL."""
    try:
        response = requests.get("https://www.google.com", timeout=5)
        return response.status_code == 200
    except requests.RequestException:
        return False
    
def check_disk_space():
    """Check if available disk space is at least 1 GB."""
    usage = shutil.disk_usage("C:\\")
    free_gb = usage.free / (1024 ** 3)
    return free_gb >= 1, round(free_gb, 2)


def main():
    start_total = time.time()
    parser = argparse.ArgumentParser(description="Developer onboarding checker")
    parser.add_argument("--verbose", action="store_true", help="Show extra details")
    parser.add_argument("--fix", action="store_true", help="Auto-install missing packages")
    args = parser.parse_args()
    results = []
    """Main execution function."""
    print("=== Developer Onboarding Check ===")

    passed = 0
    total = 0

    
    start = time.time()

    total += 1
    is_valid, version_str = check_python_version()

    elapsed = round(time.time() - start, 4)
    
    total += 1
    in_venv = check_virtual_environment()

    for package in ["pylint", "black", "numpy"]:
        total += 1
        installed, version = check_package_installed(package)

    if installed:
        message = f"[PASS] Python version: {version_str} ({elapsed}s)"
        print(message)
        results.append(message)
        passed += 1
    else:
       if not installed:
            message = f"[FAIL] {package} not installed"
            print(message)
            results.append(message)

            if args.fix:
                print(f"Attempting to install {package}...")
                import subprocess
                subprocess.call(["pip", "install", package])

    if in_venv:
        print("[PASS] Virtual environment: Active")
        passed += 1
    else:
        print("[FAIL] Virtual environment: Not Active")

    if is_valid:
        message = "[PASS] Python version..."
        print(message)
        results.append(message)
        passed += 1
    else:
        print(f"[FAIL] Python version: {version_str} (>= 3.10 required)")

    total += 1
    internet_ok = check_internet_connection()

    if internet_ok:
        print("[PASS] Internet connectivity: OK")
        passed += 1
    else:
        print("[FAIL] Internet connectivity: Not Available")

    print("---")
    print(f"Result: {passed}/{total} checks passed")

    total += 1
    disk_ok, free_gb = check_disk_space()

    if disk_ok:
        message = f"[PASS] Disk space: {free_gb} GB available"
        passed += 1
    else:
        message = f"[WARN] Low disk space: {free_gb} GB available"

    print(message)
    results.append(message)

    summary = f"Result: {passed}/{total} checks passed"
    print("---")
    print(summary)
    results.append("---")
    results.append(summary)

    with open("setup_report.txt", "w", encoding="utf-8") as file:
        for line in results:
            file.write(line + "\n")

    print("Report saved to setup_report.txt")
    
    total_time = round(time.time() - start_total, 4)
    print(f"Total execution time: {total_time}s")
    results.append(f"Total execution time: {total_time}s")


if __name__ == "__main__":
    main()