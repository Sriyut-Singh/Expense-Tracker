#!/usr/bin/env python3
"""
Expense Tracker — GUI Edition
A feature-rich desktop expense tracker built with Tkinter.
Stores data locally in JSON format so your records persist between sessions.

Author: SRIYUT SINGH
"""

import json
import os
import sys
import csv
from datetime import datetime, date
from pathlib import Path
from typing import List, Dict, Optional
from collections import defaultdict

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog

AUTHOR = "SRIYUT SINGH"

# ── Data path (platform-aware) ──────────────────────────────────────────────
def get_data_path() -> Path:
    """Return an OS-appropriate path for storing expense data.
    This file persists between runs, so closing and reopening the app
    will not lose any previously entered expenses."""
    if sys.platform == "win32":
        base = Path(os.environ.get("APPDATA", Path.home()))
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))

    data_dir = base / "ExpenseTracker"
    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir / "expenses.json"


DATA_FILE = get_data_path()

CATEGORIES = [
    "Food & Dining",
    "Transport",
    "Shopping",
    "Entertainment",
    "Health & Medical",
    "Utilities & Bills",
    "Rent & Housing",
    "Education",
    "Travel",
    "Personal Care",
    "Gifts & Donations",
    "Other",
]

# ── Colours / theme ──────────────────────────────────────────────────────────
BG = "#1e1f29"
CARD_BG = "#282a3a"
ACCENT = "#7c5cff"
ACCENT_2 = "#5cffb0"
DANGER = "#ff5c7c"
TEXT = "#f1f1f6"
SUBTEXT = "#9a9ab0"
FONT = "Segoe UI"


# ── JSON persistence ─────────────────────────────────────────────────────────
def load_expenses() -> List[Dict]:
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []


def save_expenses(expenses: List[Dict]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2, ensure_ascii=False)


def next_id(expenses: List[Dict]) -> int:
    return max((e["id"] for e in expenses), default=0) + 1


# ── Main Application ─────────────────────────────────────────────────────────
class ExpenseTrackerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("💰 Expense Tracker")
        self.geometry("1000x640")
        self.minsize(880, 560)
        self.configure(bg=BG)

        self.expenses: List[Dict] = load_expenses()

        self._build_style()
        self._build_layout()
        self.refresh_all()

    # ── Styling ──────────────────────────────────────────────────────────
    def _build_style(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("Treeview",
                         background=CARD_BG,
                         fieldbackground=CARD_BG,
                         foreground=TEXT,
                         rowheight=28,
                         borderwidth=0,
                         font=(FONT, 10))
        style.configure("Treeview.Heading",
                         background=BG,
                         foreground=ACCENT_2,
                         font=(FONT, 10, "bold"),
                         borderwidth=0)
        style.map("Treeview", background=[("selected", ACCENT)])

        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=CARD_BG, foreground=TEXT,
                         padding=(16, 8), font=(FONT, 10, "bold"))
        style.map("TNotebook.Tab", background=[("selected", ACCENT)],
                  foreground=[("selected", "#ffffff")])

        style.configure("TCombobox", fieldbackground=CARD_BG, background=CARD_BG,
                         foreground=TEXT)

    # ── Layout ───────────────────────────────────────────────────────────
    def _build_layout(self):
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=20, pady=(16, 4))

        tk.Label(header, text="💰 Expense Tracker", bg=BG, fg=TEXT,
                 font=(FONT, 20, "bold")).pack(side="left")

        self.summary_var = tk.StringVar()
        tk.Label(header, textvariable=self.summary_var, bg=BG, fg=ACCENT_2,
                 font=(FONT, 11, "bold")).pack(side="right")

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=20, pady=10)

        self.tab_add = tk.Frame(self.notebook, bg=BG)
        self.tab_view = tk.Frame(self.notebook, bg=BG)
        self.tab_summary = tk.Frame(self.notebook, bg=BG)

        self.notebook.add(self.tab_add, text="➕ Add Expense")
        self.notebook.add(self.tab_view, text="📋 View / Manage")
        self.notebook.add(self.tab_summary, text="📊 Summary")

        self._build_add_tab()
        self._build_view_tab()
        self._build_summary_tab()

        footer = tk.Frame(self, bg=BG)
        footer.pack(fill="x", padx=20, pady=(0, 10))
        tk.Label(footer, text=f"Data file: {DATA_FILE}", bg=BG, fg=SUBTEXT,
                 font=(FONT, 8)).pack(side="left")
        tk.Label(footer, text=f"© {date.today().year} {AUTHOR}", bg=BG, fg=SUBTEXT,
                 font=(FONT, 8)).pack(side="right")

    # ── Add tab ──────────────────────────────────────────────────────────
    def _build_add_tab(self):
        card = tk.Frame(self.tab_add, bg=CARD_BG, padx=30, pady=30)
        card.pack(padx=40, pady=30, fill="x")

        def label(text, row):
            tk.Label(card, text=text, bg=CARD_BG, fg=TEXT,
                     font=(FONT, 11)).grid(row=row, column=0, sticky="w", pady=8, padx=(0, 16))

        entry_opts = dict(bg="#33354a", fg=TEXT, insertbackground=TEXT,
                           relief="flat", font=(FONT, 11))

        label("Amount (₹)", 0)
        self.amount_var = tk.StringVar()
        tk.Entry(card, textvariable=self.amount_var, **entry_opts, width=30).grid(row=0, column=1, sticky="w")

        label("Description", 1)
        self.desc_var = tk.StringVar()
        tk.Entry(card, textvariable=self.desc_var, **entry_opts, width=30).grid(row=1, column=1, sticky="w")

        label("Category", 2)
        self.category_var = tk.StringVar(value=CATEGORIES[0])
        cat_box = ttk.Combobox(card, textvariable=self.category_var, values=CATEGORIES,
                                state="readonly", width=28, font=(FONT, 10))
        cat_box.grid(row=2, column=1, sticky="w")

        label("Date (YYYY-MM-DD)", 3)
        self.date_var = tk.StringVar(value=date.today().isoformat())
        tk.Entry(card, textvariable=self.date_var, **entry_opts, width=30).grid(row=3, column=1, sticky="w")

        label("Note (optional)", 4)
        self.note_var = tk.StringVar()
        tk.Entry(card, textvariable=self.note_var, **entry_opts, width=30).grid(row=4, column=1, sticky="w")

        btn = tk.Button(card, text="Add Expense", command=self.add_expense,
                         bg=ACCENT, fg="white", activebackground=ACCENT_2,
                         relief="flat", font=(FONT, 11, "bold"), padx=20, pady=8,
                         cursor="hand2")
        btn.grid(row=5, column=1, sticky="w", pady=(20, 0))

    def add_expense(self):
        raw_amount = self.amount_var.get().strip()
        try:
            amount = round(float(raw_amount), 2)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Amount", "Please enter a positive number for amount.")
            return

        desc = self.desc_var.get().strip() or "Unnamed expense"
        category = self.category_var.get()

        raw_date = self.date_var.get().strip() or date.today().isoformat()
        try:
            datetime.strptime(raw_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Invalid Date", "Please use YYYY-MM-DD format.")
            return

        note = self.note_var.get().strip()

        expense = {
            "id": next_id(self.expenses),
            "amount": amount,
            "description": desc,
            "category": category,
            "date": raw_date,
            "note": note,
            "created_at": datetime.now().isoformat(),
        }
        self.expenses.append(expense)
        save_expenses(self.expenses)

        # reset fields
        self.amount_var.set("")
        self.desc_var.set("")
        self.note_var.set("")
        self.date_var.set(date.today().isoformat())

        self.refresh_all()
        messagebox.showinfo("Success", f"Expense added! (ID #{expense['id']})")

    # ── View tab ─────────────────────────────────────────────────────────
    def _build_view_tab(self):
        top = tk.Frame(self.tab_view, bg=BG)
        top.pack(fill="x", padx=10, pady=10)

        tk.Label(top, text="Search:", bg=BG, fg=TEXT, font=(FONT, 10)).pack(side="left")
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(top, textvariable=self.search_var, bg="#33354a", fg=TEXT,
                                 insertbackground=TEXT, relief="flat", font=(FONT, 10), width=25)
        search_entry.pack(side="left", padx=8)
        search_entry.bind("<KeyRelease>", lambda e: self.refresh_table())

        tk.Label(top, text="Category:", bg=BG, fg=TEXT, font=(FONT, 10)).pack(side="left", padx=(16, 0))
        self.filter_cat_var = tk.StringVar(value="All")
        cat_filter = ttk.Combobox(top, textvariable=self.filter_cat_var,
                                   values=["All"] + CATEGORIES, state="readonly", width=20)
        cat_filter.pack(side="left", padx=8)
        cat_filter.bind("<<ComboboxSelected>>", lambda e: self.refresh_table())

        tk.Button(top, text="✏ Edit", command=self.edit_selected, bg=ACCENT_2, fg="#1e1f29",
                  relief="flat", font=(FONT, 10, "bold"), padx=12, cursor="hand2").pack(side="right", padx=4)
        tk.Button(top, text="🗑 Delete", command=self.delete_selected, bg=DANGER, fg="white",
                  relief="flat", font=(FONT, 10, "bold"), padx=12, cursor="hand2").pack(side="right", padx=4)
        tk.Button(top, text="📤 Export CSV", command=self.export_csv, bg=ACCENT, fg="white",
                  relief="flat", font=(FONT, 10, "bold"),
                  padx=12, cursor="hand2").pack(side="right", padx=4)

        columns = ("id", "date", "category", "description", "amount", "note")
        self.tree = ttk.Treeview(self.tab_view, columns=columns, show="headings", height=18)
        headers = {"id": "ID", "date": "Date", "category": "Category",
                   "description": "Description", "amount": "Amount (₹)", "note": "Note"}
        widths = {"id": 50, "date": 100, "category": 140, "description": 260, "amount": 110, "note": 160}
        for col in columns:
            self.tree.heading(col, text=headers[col])
            self.tree.column(col, width=widths[col], anchor="w")
        self.tree.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    def refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        kw = self.search_var.get().strip().lower()
        cat = self.filter_cat_var.get()

        rows = self.expenses[:]
        if cat != "All":
            rows = [e for e in rows if e["category"] == cat]
        if kw:
            rows = [e for e in rows if kw in e["description"].lower() or kw in (e.get("note") or "").lower()]

        rows.sort(key=lambda x: x["date"], reverse=True)

        for e in rows:
            self.tree.insert("", "end", iid=str(e["id"]),
                              values=(e["id"], e["date"], e["category"], e["description"],
                                      f"{e['amount']:,.2f}", e.get("note", "")))

    def _get_selected_expense(self) -> Optional[Dict]:
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("No Selection", "Please select an expense first.")
            return None
        eid = int(sel[0])
        return next((e for e in self.expenses if e["id"] == eid), None)

    def delete_selected(self):
        match = self._get_selected_expense()
        if not match:
            return
        if messagebox.askyesno("Confirm Delete",
                                f"Delete '{match['description']}' (₹{match['amount']:,.2f})?"):
            self.expenses.remove(match)
            save_expenses(self.expenses)
            self.refresh_all()

    def edit_selected(self):
        match = self._get_selected_expense()
        if not match:
            return
        EditDialog(self, match, self.on_edit_saved)

    def on_edit_saved(self, updated: Dict):
        save_expenses(self.expenses)
        self.refresh_all()

    def export_csv(self):
        if not self.expenses:
            messagebox.showwarning("No Data", "There are no expenses to export.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".csv",
                                             filetypes=[("CSV files", "*.csv")],
                                             initialfile="expenses_export.csv")
        if not path:
            return
        try:
            with open(path, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=["id", "date", "category", "description",
                                                         "amount", "note", "created_at"])
                writer.writeheader()
                writer.writerows(self.expenses)
            messagebox.showinfo("Exported", f"Exported {len(self.expenses)} records to:\n{path}")
        except IOError as ex:
            messagebox.showerror("Export Failed", str(ex))

    # ── Summary tab ──────────────────────────────────────────────────────
    def _build_summary_tab(self):
        self.summary_frame = tk.Frame(self.tab_summary, bg=BG)
        self.summary_frame.pack(fill="both", expand=True, padx=20, pady=20)

    def refresh_summary(self):
        for widget in self.summary_frame.winfo_children():
            widget.destroy()

        if not self.expenses:
            tk.Label(self.summary_frame, text="No data yet. Add an expense to see your summary!",
                     bg=BG, fg=SUBTEXT, font=(FONT, 12)).pack(pady=40)
            return

        total = sum(e["amount"] for e in self.expenses)
        avg = total / len(self.expenses)
        this_month = date.today().strftime("%Y-%m")
        month_total = sum(e["amount"] for e in self.expenses if e["date"].startswith(this_month))

        stats = tk.Frame(self.summary_frame, bg=BG)
        stats.pack(fill="x", pady=(0, 20))

        def stat_card(parent, title, value, color):
            f = tk.Frame(parent, bg=CARD_BG, padx=20, pady=16)
            f.pack(side="left", expand=True, fill="x", padx=6)
            tk.Label(f, text=title, bg=CARD_BG, fg=SUBTEXT, font=(FONT, 9)).pack(anchor="w")
            tk.Label(f, text=value, bg=CARD_BG, fg=color, font=(FONT, 16, "bold")).pack(anchor="w")

        stat_card(stats, "TOTAL SPENT", f"₹{total:,.2f}", ACCENT_2)
        stat_card(stats, "THIS MONTH", f"₹{month_total:,.2f}", ACCENT)
        stat_card(stats, "AVERAGE / RECORD", f"₹{avg:,.2f}", TEXT)
        stat_card(stats, "TOTAL RECORDS", str(len(self.expenses)), TEXT)

        tk.Label(self.summary_frame, text="By Category", bg=BG, fg=TEXT,
                 font=(FONT, 13, "bold")).pack(anchor="w", pady=(10, 8))

        cat_totals: Dict[str, float] = defaultdict(float)
        for e in self.expenses:
            cat_totals[e["category"]] += e["amount"]

        bars_frame = tk.Frame(self.summary_frame, bg=BG)
        bars_frame.pack(fill="x")

        for cat, amt in sorted(cat_totals.items(), key=lambda x: x[1], reverse=True):
            pct = amt / total * 100
            row = tk.Frame(bars_frame, bg=BG)
            row.pack(fill="x", pady=3)
            tk.Label(row, text=cat, bg=BG, fg=TEXT, font=(FONT, 9), width=20,
                     anchor="w").pack(side="left")
            bar_bg = tk.Frame(row, bg="#33354a", height=14, width=300)
            bar_bg.pack(side="left", padx=8)
            bar_bg.pack_propagate(False)
            fill_w = max(2, int(300 * pct / 100))
            tk.Frame(bar_bg, bg=ACCENT, height=14, width=fill_w).place(x=0, y=0)
            tk.Label(row, text=f"₹{amt:,.2f} ({pct:.1f}%)", bg=BG, fg=SUBTEXT,
                     font=(FONT, 9)).pack(side="left", padx=8)

    # ── Refresh everything ───────────────────────────────────────────────
    def refresh_all(self):
        total = sum(e["amount"] for e in self.expenses)
        this_month = date.today().strftime("%Y-%m")
        month_total = sum(e["amount"] for e in self.expenses if e["date"].startswith(this_month))
        self.summary_var.set(f"This month: ₹{month_total:,.2f}   |   All time: ₹{total:,.2f}")
        self.refresh_table()
        self.refresh_summary()


class EditDialog(tk.Toplevel):
    def __init__(self, parent: ExpenseTrackerApp, expense: Dict, on_save):
        super().__init__(parent)
        self.parent = parent
        self.expense = expense
        self.on_save = on_save

        self.title(f"Edit Expense #{expense['id']}")
        self.configure(bg=CARD_BG)
        self.geometry("380x360")
        self.resizable(False, False)
        self.grab_set()

        entry_opts = dict(bg="#33354a", fg=TEXT, insertbackground=TEXT,
                           relief="flat", font=(FONT, 11))

        def label(text, row):
            tk.Label(self, text=text, bg=CARD_BG, fg=TEXT,
                     font=(FONT, 10)).grid(row=row, column=0, sticky="w", padx=16, pady=8)

        label("Amount (₹)", 0)
        self.amount_var = tk.StringVar(value=str(expense["amount"]))
        tk.Entry(self, textvariable=self.amount_var, **entry_opts, width=22).grid(row=0, column=1, pady=8)

        label("Description", 1)
        self.desc_var = tk.StringVar(value=expense["description"])
        tk.Entry(self, textvariable=self.desc_var, **entry_opts, width=22).grid(row=1, column=1, pady=8)

        label("Category", 2)
        self.category_var = tk.StringVar(value=expense["category"])
        ttk.Combobox(self, textvariable=self.category_var, values=CATEGORIES,
                     state="readonly", width=20).grid(row=2, column=1, pady=8)

        label("Date", 3)
        self.date_var = tk.StringVar(value=expense["date"])
        tk.Entry(self, textvariable=self.date_var, **entry_opts, width=22).grid(row=3, column=1, pady=8)

        label("Note", 4)
        self.note_var = tk.StringVar(value=expense.get("note", ""))
        tk.Entry(self, textvariable=self.note_var, **entry_opts, width=22).grid(row=4, column=1, pady=8)

        tk.Button(self, text="Save Changes", command=self.save, bg=ACCENT, fg="white",
                  relief="flat", font=(FONT, 10, "bold"), padx=16, pady=6,
                  cursor="hand2").grid(row=5, column=1, sticky="e", padx=16, pady=(20, 0))

    def save(self):
        try:
            amount = round(float(self.amount_var.get().strip()), 2)
            if amount <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Amount", "Please enter a positive number.")
            return

        raw_date = self.date_var.get().strip()
        try:
            datetime.strptime(raw_date, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Invalid Date", "Please use YYYY-MM-DD format.")
            return

        self.expense["amount"] = amount
        self.expense["description"] = self.desc_var.get().strip() or "Unnamed expense"
        self.expense["category"] = self.category_var.get()
        self.expense["date"] = raw_date
        self.expense["note"] = self.note_var.get().strip()

        self.on_save(self.expense)
        self.destroy()


def main():
    app = ExpenseTrackerApp()
    app.mainloop()


if __name__ == "__main__":
    main()
