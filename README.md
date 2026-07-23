# 💰 Expense Tracker (Desktop GUI)

A clean, modern desktop expense tracker built in Python with **Tkinter**.
Record, view, filter, edit and summarise your daily spending — no internet or account needed.

**Author:** SRIYUT SINGH

---

## ✨ Features

| Feature | Details |
|---|---|
| ➕ Add expense | Amount, description, 12 categories, date, note — via a proper form |
| 📋 View all | Sortable, searchable table of all records |
| 🔍 Filter/Search | Live search box + category dropdown filter |
| ✏️ Edit | Update any field of an existing expense in a popup dialog |
| 🗑 Delete | With confirmation prompt |
| 📊 Summary | Totals, category breakdown with visual bars, monthly totals |
| 📤 Export CSV | Export to any path you choose, via a native file dialog |
| 💾 Persistent | Data is saved automatically to a local JSON file — close the app and reopen it any time, your expenses will still be there |
| 🎨 Modern UI | Dark-themed, card-based Tkinter interface |
| 🌍 Cross-platform | Windows · macOS · Linux |

---

## 🖥 What it looks like

The app opens as a windowed desktop application with three tabs:

- **➕ Add Expense** — a form to enter amount, description, category, date and note
- **📋 View / Manage** — a searchable, filterable table with Edit / Delete / Export actions
- **📊 Summary** — total spent, this month's spend, average per record, and a category breakdown with bar charts

---

## 💾 Your Data Is Saved Automatically

Every time you add, edit, or delete an expense, it is immediately written to a local JSON file.
**You can close the app at any time and reopen it later — all your expenses will still be there.**

No manual "save" step is needed, and no data ever leaves your computer.

| Platform | Location |
|---|---|
| Windows | `%APPDATA%\ExpenseTracker\expenses.json` |
| macOS | `~/Library/Application Support/ExpenseTracker/expenses.json` |
| Linux | `~/.local/share/ExpenseTracker/expenses.json` |

You can back up, copy, or manually edit this file (it's plain JSON).

---

## 🚀 Quick Start

### Option A — Run the pre-built executable (recommended)

| Platform | File | How to run |
|---|---|---|
| **Windows** | `ExpenseTracker.exe` | Double-click **or** open CMD → `ExpenseTracker.exe` |
| **macOS** | `ExpenseTracker` (build yourself) | Double-click, or `./ExpenseTracker` in Terminal |
| **Linux** | `ExpenseTracker` (build yourself) | `./ExpenseTracker` in terminal |

> **Windows note:** If Windows Defender shows a SmartScreen warning, click **"More info" → "Run anyway"**.
> This happens because the `.exe` isn't code-signed. The app is safe — you can verify by reading `expense_tracker.py`.

### Option B — Run from Python source

```bash
# 1. Clone or download this folder
# 2. Install dependencies (only needed if you plan to build an executable)
pip install -r requirements.txt

# 3. Run
python expense_tracker.py
```

Requires **Python 3.8+** with **Tkinter**.

> Tkinter ships built-in with Python on Windows and macOS.
> On Linux you may need to install it separately:
> - Ubuntu/Debian: `sudo apt install python3-tk`
> - Fedora: `sudo dnf install python3-tkinter`

---

## 🏗 Build Your Own Executable

### Windows

```bat
build_windows.bat
```

Output: `dist\ExpenseTracker.exe`

### macOS / Linux

```bash
chmod +x build_unix.sh
./build_unix.sh
```

Output: `dist/ExpenseTracker`

### Manual (any platform)

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name ExpenseTracker expense_tracker.py
```

---

## 📋 Categories

1. Food & Dining
2. Transport
3. Shopping
4. Entertainment
5. Health & Medical
6. Utilities & Bills
7. Rent & Housing
8. Education
9. Travel
10. Personal Care
11. Gifts & Donations
12. Other

---

## 📤 CSV Export

From the **View / Manage** tab, click **📤 Export CSV** and choose a save location via the file dialog.
The export contains: `id, date, category, description, amount, note, created_at`
You can open this in **Microsoft Excel**, **Google Sheets**, or any spreadsheet app.

---

## 🗂 Project Structure

```
expense_tracker/
├── expense_tracker.py      # Main GUI application (Tkinter, single file)
├── expense_tracker.spec    # PyInstaller spec (advanced builds)
├── requirements.txt        # Python dependencies
├── build_windows.bat       # One-click Windows build script
├── build_unix.sh           # One-click macOS / Linux build script
├── README.md               # This file
└── dist/
    └── ExpenseTracker      # Built binary (after building)
```

---

## 🔧 Dependencies

| Package | Purpose |
|---|---|
| `tkinter` | GUI toolkit (built into standard Python) |
| `pyinstaller` | Build `.exe` / binary (build-time only) |

---

## 💡 Learning Concepts Covered

This project is a great introduction to:

- **GUI programming** — Tkinter widgets, layout managers, dialogs, styling
- **File I/O** — reading/writing JSON with the `json` module
- **Data persistence** — automatically saving app state between sessions
- **Data structures** — lists of dictionaries
- **Input validation** — form validation with user-friendly error dialogs
- **Platform detection** — `sys.platform`, `os.environ`
- **Date/time handling** — `datetime`, `date` modules
- **CSV export** — `csv.DictWriter`
- **Packaging** — PyInstaller single-file windowed executables
- **Event-driven programming** — button callbacks, live search, table selection

---

## 🐛 Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'tkinter'` | Install Tkinter for your OS (see Quick Start above) |
| `.exe` blocked by antivirus | Expected for unsigned code; add an exclusion or build from source |
| `Permission denied` on Linux/Mac binary | `chmod +x dist/ExpenseTracker` |
| Data file not found | Created automatically on first run |
| Window looks tiny / oddly scaled | Resize the window — it has a sensible minimum size but is fully resizable |

---

## 📄 License

MIT — free to use, modify, and distribute.

---

## 👤 Author

**SRIYUT SINGH**
