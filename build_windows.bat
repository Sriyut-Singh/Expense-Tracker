@echo off
REM ============================================================
REM  build_windows.bat  —  Build ExpenseTracker.exe for Windows
REM  Author: SRIYUT SINGH
REM ============================================================

echo.
echo  ======================================
echo   Expense Tracker — Windows Build
echo  ======================================
echo.

REM Check Python
python --version >nul 2>&1
IF ERRORLEVEL 1 (
    echo  [ERROR] Python not found. Install from https://python.org
    pause & exit /b 1
)

echo  [1/3] Installing dependencies...
pip install pyinstaller --quiet

echo  [2/3] Building executable...
pyinstaller --onefile --windowed --name ExpenseTracker expense_tracker.py

echo  [3/3] Done!
echo.
echo  Your executable is at: dist\ExpenseTracker.exe
echo.
pause
