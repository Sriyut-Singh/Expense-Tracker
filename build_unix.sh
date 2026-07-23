#!/usr/bin/env bash
# ============================================================
#  build_unix.sh  —  Build ExpenseTracker binary for Mac/Linux
#  Author: SRIYUT SINGH
# ============================================================

set -e

echo ""
echo " ======================================"
echo "  Expense Tracker — Mac / Linux Build"
echo " ======================================"
echo ""

# Detect OS
OS="$(uname -s)"
case "$OS" in
    Darwin)  PLATFORM="macOS" ;;
    Linux)   PLATFORM="Linux" ;;
    *)       PLATFORM="Unknown" ;;
esac
echo " Platform: $PLATFORM"

# Check Python
if ! command -v python3 &>/dev/null; then
    echo " [ERROR] python3 not found."
    echo "   macOS:  brew install python"
    echo "   Ubuntu: sudo apt install python3"
    exit 1
fi

# Check Tkinter
if ! python3 -c "import tkinter" &>/dev/null; then
    echo " [ERROR] tkinter not found."
    echo "   macOS:  brew install python-tk"
    echo "   Ubuntu: sudo apt install python3-tk"
    exit 1
fi

echo " [1/3] Installing dependencies..."
pip3 install pyinstaller --quiet

echo " [2/3] Building binary..."
pyinstaller --onefile --windowed --name ExpenseTracker expense_tracker.py

echo " [3/3] Done!"
echo ""
echo " Your binary is at: dist/ExpenseTracker"
echo ""
echo " Run it with:  ./dist/ExpenseTracker"
echo ""
