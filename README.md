# Tayronuk PassGen

A small password generator with a window, written in Python and Tkinter. It runs on your computer and doesn't connect to the internet.

## What it does

- Length from 8 to 32 characters
- Uppercase letters, numbers and symbols can be turned on or off
- Shows a simple strength label based on the length and the options
- Copies the password with one button

## Usage

You only need Python 3. There is nothing to install.

```bash
git clone https://github.com/tayronuk/tayronuk-PassGen.git
cd tayronuk-PassGen
python main.py
```

Passwords come from Python's `secrets` module, which is made for this kind of use. Nothing is saved, so keep the password somewhere safe.

## License

MIT
