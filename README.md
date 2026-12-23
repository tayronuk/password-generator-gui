# Password Generator

[Türkçe](README.tr.md)

[![tests](https://github.com/tayronuk/password-generator-gui/actions/workflows/tests.yml/badge.svg)](https://github.com/tayronuk/password-generator-gui/actions/workflows/tests.yml)

A small desktop window that makes random passwords. It works offline and needs nothing except Python.

![The window](docs/window.png)

## Usage

You need Python 3.9 or newer.

```bash
git clone https://github.com/tayronuk/password-generator-gui.git
cd password-generator-gui
python main.py
```

On Linux you may have to install Tkinter first: `sudo apt install python3-tk`.

## How it works

- Passwords come from Python's `secrets` module, which is made for this.
- Every group you tick (A-Z, 0-9, symbols) shows up at least once.
- The strength is worked out from the length and the number of possible characters, not guessed.
- After you press Copy, the clipboard is cleared in 30 seconds if the password is still in it. Windows clipboard history (Win+V) keeps its own copy, so turn that off if it matters to you.
- Nothing is saved. Put the password in a password manager.

## License

MIT
