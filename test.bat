@echo off
REM Test runner batch script for Windows
REM Enterprise AI Assistant Platform

if "%1"=="help" goto :help
if "%1"=="install" goto :install
if "%1"=="unit" goto :unit
if "%1"=="integration" goto :integration
if "%1"=="e2e" goto :e2e
if "%1"=="all" goto :all
if "%1"=="coverage" goto :coverage
if "%1"=="clean" goto :clean
if "%1"=="" goto :all

:help
echo Available commands:
echo   install     - Install test dependencies
echo   unit        - Run unit tests only
echo   integration - Run integration tests only
echo   e2e         - Run end-to-end tests only
echo   all         - Run all tests (default)
echo   coverage    - Run tests with coverage report
echo   clean       - Clean test artifacts
echo   help        - Show this help
goto :end

:install
echo Installing test dependencies...
pip install -r requirements-test.txt
echo Test dependencies installed.
goto :end

:unit
echo Running unit tests...
python -m pytest tests/unit/ -v
goto :end

:integration
echo Running integration tests...
python -m pytest tests/integration/ -v
goto :end

:e2e
echo Running end-to-end tests...
python -m pytest tests/e2e/ -v
goto :end

:all
echo Running all tests...
python -m pytest tests/ -v
goto :end

:coverage
echo Running tests with coverage...
python -m pytest tests/ -v --cov=. --cov-report=term-missing --cov-report=html
echo Coverage report generated in htmlcov/
goto :end

:clean
echo Cleaning test artifacts...
if exist htmlcov rmdir /s /q htmlcov
if exist .coverage del .coverage
if exist coverage.xml del coverage.xml
if exist .pytest_cache rmdir /s /q .pytest_cache
echo Test artifacts cleaned.
goto :end

:end