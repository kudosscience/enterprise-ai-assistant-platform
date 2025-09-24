#!/usr/bin/env python3
"""
Test runner script for Enterprise AI Assistant Platform
Provides convenient commands for running different test suites
"""

import sys
import subprocess
import argparse
from pathlib import Path


def run_command(cmd, capture_output=False):
    """Run a command and handle errors"""
    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=capture_output, text=True)
    
    if result.returncode != 0:
        print(f"Command failed with exit code {result.returncode}")
        if capture_output and result.stderr:
            print(f"Error: {result.stderr}")
        sys.exit(result.returncode)
    
    return result


def run_unit_tests(coverage=True, verbose=True):
    """Run unit tests"""
    cmd = ["python", "-m", "pytest", "tests/unit/"]
    
    if verbose:
        cmd.append("-v")
    
    if coverage:
        cmd.extend(["--cov=.", "--cov-report=term-missing"])
    
    run_command(cmd)


def run_integration_tests(verbose=True):
    """Run integration tests"""
    cmd = ["python", "-m", "pytest", "tests/integration/"]
    
    if verbose:
        cmd.append("-v")
    
    run_command(cmd)


def run_e2e_tests(verbose=True):
    """Run end-to-end tests"""
    cmd = ["python", "-m", "pytest", "tests/e2e/"]
    
    if verbose:
        cmd.append("-v")
    
    run_command(cmd)


def run_all_tests(coverage=True, verbose=True):
    """Run all tests"""
    cmd = ["python", "-m", "pytest", "tests/"]
    
    if verbose:
        cmd.append("-v")
    
    if coverage:
        cmd.extend(["--cov=.", "--cov-report=term-missing", "--cov-report=html"])
    
    run_command(cmd)


def run_specific_test(test_path, verbose=True):
    """Run a specific test file or test function"""
    cmd = ["python", "-m", "pytest", test_path]
    
    if verbose:
        cmd.append("-v")
    
    run_command(cmd)


def check_test_environment():
    """Check if test environment is properly set up"""
    print("Checking test environment...")
    
    # Check if pytest is installed
    try:
        result = run_command(["python", "-m", "pytest", "--version"], capture_output=True)
        print(f"pytest version: {result.stdout.strip()}")
    except subprocess.CalledProcessError:
        print("ERROR: pytest is not installed. Run: pip install -r requirements-test.txt")
        sys.exit(1)
    
    # Check if test directories exist
    test_dirs = ["tests/unit", "tests/integration", "tests/e2e"]
    for test_dir in test_dirs:
        if not Path(test_dir).exists():
            print(f"WARNING: Test directory {test_dir} does not exist")
    
    print("Test environment check complete.")


def main():
    """Main function to handle command line arguments"""
    parser = argparse.ArgumentParser(description="Test runner for Enterprise AI Assistant Platform")
    parser.add_argument("--check-env", action="store_true", help="Check test environment setup")
    parser.add_argument("--unit", action="store_true", help="Run unit tests only")
    parser.add_argument("--integration", action="store_true", help="Run integration tests only")
    parser.add_argument("--e2e", action="store_true", help="Run end-to-end tests only")
    parser.add_argument("--all", action="store_true", help="Run all tests")
    parser.add_argument("--test", type=str, help="Run specific test file or function")
    parser.add_argument("--no-coverage", action="store_true", help="Disable coverage reporting")
    parser.add_argument("--quiet", action="store_true", help="Run tests in quiet mode")
    
    args = parser.parse_args()
    
    # Set verbosity
    verbose = not args.quiet
    coverage = not args.no_coverage
    
    if args.check_env:
        check_test_environment()
    elif args.unit:
        run_unit_tests(coverage=coverage, verbose=verbose)
    elif args.integration:
        run_integration_tests(verbose=verbose)
    elif args.e2e:
        run_e2e_tests(verbose=verbose)
    elif args.test:
        run_specific_test(args.test, verbose=verbose)
    elif args.all:
        run_all_tests(coverage=coverage, verbose=verbose)
    else:
        # Default: run all tests
        print("Running all tests (use --help for more options)")
        run_all_tests(coverage=coverage, verbose=verbose)


if __name__ == "__main__":
    main()