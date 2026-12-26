# Quant Python typing

Learn Python and touch typing together. It has four kinds of exercise, 83 in all:

- 29 basics lessons
- 32 snippets for quant work: R to Python, quant, and production code
- 14 systems lessons: how larger programs are built
- 8 bug hunts: code that runs but gives a wrong result

[LEARN.md](LEARN.md) has the study plan, the rules for using AI, the reading list and a project to build.

## Start

```bash
python -m pip install -r requirements.txt
```

```bash
python app.py
```

The page opens at http://127.0.0.1:8765. Choose your keyboard layout first; in Chrome it is often detected for you. An on-screen keyboard with shadow hands then shows which finger reaches for which key, so you don't need to look down. For a US layout on a Hungarian or German keyboard (Enter taller than it is wide), choose **US on an ISO keyboard**.

## How it works

### Touch typing

Each day, **Next up** starts with a warm-up of four short rounds. The first is a **daily check** without any help, so you see what stuck; the Progress charts follow it. Then come Python words, symbols, and **weak spots**: lines of real code with the keys and key pairs (such as `):` or `[i`) you miss or hesitate on most. You can skip the warm-up for the day.

- **Finger guide**: shadow hands rest on the home row and the finger that types the next key reaches for it, with Shift or AltGr/Option where needed. Keys are coloured by finger. By default (**When I need it**) it helps only with keys you don't know yet, and otherwise after a slip or a pause of 1.5 seconds. You can also set it to **Always** or **Never**. [LEARN.md](LEARN.md) explains why it steps back.
- **Strict typing** (on by default): a wrong key stays wrong and you carry on, as in a real typing test, and WPM counts only correct keys. To pass, you also need a steady rhythm: no more than 3 pauses of over 2 seconds in the middle of a line. With it off, you must press the right key before you can move on.
- **Speed test**: 1 or 3 minutes of real Python without help, against a WPM goal you set.
- **Progress**: your streak, minutes today against your daily goal, your level, daily WPM and accuracy charts, and a keyboard heat map of where you miss, and your weakest key pairs.

### Python

Basics lessons start with **Learn**: a short explanation, then a small program whose output you work out in your head. After that, every lesson and snippet has the same three stages:

1. **Copy**: type the code as shown. You need 95% accuracy to pass, and with strict typing a steady rhythm.
2. **Fill in**: type the missing parts. Any answer that passes the tests counts.
3. **From memory**: write the whole function. It comes back for review after 1, 3, 7, 14 and 30 days.

All but one of the systems lessons end with **Read real code**: you answer a question about a well-known open-source project, then compare. Download the source for it once with `python get_reading.py`. In a **bug hunt** you write down what is wrong before you can run anything.

If you pass **From memory** without looking, the earlier steps are ticked off too.

**Next up** opens a due review, then whatever you've started, then the basics. After that it mixes the topics. **Symbols** drills the symbols you miss or hesitate on most, whenever you like.

Your progress is saved after every keystroke and answer, to `progress.json` in this folder (Git ignores it). Back that file up to keep your progress, or copy it to another computer. If you open the app in a different browser, it still picks up where you left off.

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

To make it a lesson, add `--- learn`, `--- predict`, `--- why` and `--- answer` before `--- code`. The answer is one line, exactly as Python prints it. Copy the layout from a file starting with `0`.

For a bug hunt, use `--- bug`, `--- code`, `--- why` and `--- tests`. For a reading step, copy the `--- read` layout from `4_Systems.txt`.

`«»` marks the parts hidden in stage 2. `np` and `pd` are already imported. Don't add confidential code from work.

Check that every solution passes, and that every blank is really tested:

```bash
python -m pytest
```
