"""
Developer Onboarding Setup Checker
Checks if Python development environment is properly configured.
"""

import sys
import importlib.metadata
import requests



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



def main():
    results = []
    """Main execution function."""
    print("=== Developer Onboarding Check ===")

    passed = 0
    total = 0

    total += 1
    is_valid, version_str = check_python_version()

    total += 1
    in_venv = check_virtual_environment()

    for package in ["pylint", "black", "numpy"]:
        total += 1
        installed, version = check_package_installed(package)

    if installed:
        message = "[PASS] Python version..."
        print(message)
        results.append(message)
        passed += 1
    else:
        print(f"[FAIL] {package} not installed")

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


    summary = f"Result: {passed}/{total} checks passed"
    print("---")
    print(summary)
    results.append("---")
    results.append(summary)

    with open("setup_report.txt", "w", encoding="utf-8") as file:
        for line in results:
            file.write(line + "\n")

    print("Report saved to setup_report.txt")



if __name__ == "__main__":
    main()