"""Offline password generator with a small window."""
import math
import secrets
import string

LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*()-_=+"
CLEAR_AFTER_MS = 30_000


def generate(length, upper=True, digits=True, symbols=True):
    """Return a random password with at least one character from every chosen group."""
    groups = [LOWER] + [g for g, on in ((UPPER, upper), (DIGITS, digits), (SYMBOLS, symbols)) if on]
    if length < len(groups):
        raise ValueError("password is too short for the chosen groups")
    alphabet = "".join(groups)
    while True:
        # Drawing again keeps every valid password equally likely.
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        if all(any(c in group for c in password) for group in groups):
            return password


def strength(length, upper=True, digits=True, symbols=True):
    """Return (bits, label) for a random password with these settings."""
    size = 26 + 26 * upper + 10 * digits + len(SYMBOLS) * symbols
    bits = int(length * math.log2(size))
    if bits < 50:
        return bits, "weak"
    if bits < 75:
        return bits, "good"
    return bits, "strong"


def run():
    import tkinter as tk

    bg, panel, fg, dim, accent = "#0b0b0d", "#18181b", "#f4f4f5", "#a1a1aa", "#10b981"
    colors = {"weak": "#f87171", "good": "#fbbf24", "strong": accent}

    root = tk.Tk()
    root.title("PassGen")
    root.configure(bg=bg, padx=28, pady=24)
    root.resizable(False, False)

    password = tk.StringVar()
    length = tk.IntVar(value=16)
    options = {name: tk.BooleanVar(value=True) for name in ("upper", "digits", "symbols")}

    tk.Entry(root, textvariable=password, font=("Consolas", 15), justify="center", width=36,
             bg=panel, fg=fg, insertbackground=fg, readonlybackground=panel, state="readonly",
             relief="flat").pack(ipady=12, fill="x")
    info = tk.Label(root, bg=bg, font=("Segoe UI", 10))
    info.pack(pady=(10, 6))

    def refresh(*_):
        chosen = {name: var.get() for name, var in options.items()}
        password.set(generate(length.get(), **chosen))
        bits, label = strength(length.get(), **chosen)
        info.config(text=f"{label}, about {bits} bits", fg=colors[label])

    tk.Scale(root, variable=length, from_=8, to=64, orient="horizontal", label="Length",
             command=refresh, bg=bg, fg=dim, troughcolor=panel, activebackground=accent,
             highlightthickness=0, bd=0, font=("Segoe UI", 10)).pack(fill="x", pady=(0, 10))

    row = tk.Frame(root, bg=bg)
    row.pack(pady=(0, 16))
    for name, text in (("upper", "A-Z"), ("digits", "0-9"), ("symbols", "!@#$")):
        tk.Checkbutton(row, text=text, variable=options[name], command=refresh, bg=bg, fg=fg,
                       selectcolor=panel, activebackground=bg, activeforeground=fg,
                       font=("Segoe UI", 10)).pack(side="left", padx=10)

    def clear(copied):
        try:
            if root.clipboard_get() == copied:
                root.clipboard_clear()
        except tk.TclError:
            pass
        copy_button.config(text="Copy")

    def copy():
        root.clipboard_clear()
        root.clipboard_append(password.get())
        copy_button.config(text="Copied, clears in 30 s")
        root.after(CLEAR_AFTER_MS, clear, password.get())

    buttons = tk.Frame(root, bg=bg)
    buttons.pack(fill="x")
    style = {"relief": "flat", "bd": 0, "font": ("Segoe UI", 10, "bold"), "pady": 9}
    tk.Button(buttons, text="New password", command=refresh, bg=panel, fg=fg,
              activebackground="#27272a", activeforeground=fg, **style
              ).pack(side="left", expand=True, fill="x", padx=(0, 6))
    copy_button = tk.Button(buttons, text="Copy", command=copy, bg=accent, fg=bg,
                            activebackground="#34d399", activeforeground=bg, **style)
    copy_button.pack(side="left", expand=True, fill="x", padx=(6, 0))

    refresh()
    return root


if __name__ == "__main__":
    run().mainloop()
