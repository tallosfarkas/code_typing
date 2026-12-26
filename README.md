# Quant Python typing

Practise typing and writing Python for quant work. There are 32 snippets in three topics: R to Python, quant, and production code.

## Start

```bash
python -m pip install -r requirements.txt
```

```bash
python app.py
```

The page opens at http://127.0.0.1:8765. Choose your keyboard layout first to see how to type each symbol.

## How it works

1. **Copy**: type the code as shown. You need 95% accuracy to pass. A wrong key must be corrected before you move on, and counts once.
2. **Fill in**: type the missing parts. Any answer that passes the tests counts.
3. **From memory**: write the whole function. It comes back for review after 1, 3, 7, 14 and 30 days.

**Next up** opens a due review, or else your next unfinished snippet. **Symbols** drills the symbols you miss or hesitate on most.

Progress is saved in your browser, so keep to the same browser and port.

The app only listens on your own computer. It runs the code you type with your normal user rights, just as `python file.py` would.

## Add a snippet

Add a block to a file in `snippets/`, then restart the app:

```
=== my-id | Title
prompt: What the function must do, on one line.
r: the R equivalent (optional)
--- code
def double(x: float) -> float:
    return «x * 2»
--- tests
assert double(2) == 4
```

`«»` marks the parts hidden in stage 2. `np` and `pd` are already imported. Don't add confidential code from work.

Check that every solution passes, and that every blank is really tested:

```bash
python -m pytest
```
