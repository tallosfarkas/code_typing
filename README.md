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

The page opens at http://127.0.0.1:8765. Choose your keyboard first, so the app can show how to type each symbol. If you use a Mac set to US and its Enter key is taller than it is wide, choose **US, Mac (tall Enter)**: `` ` `` and `\` sit in different places there.

## How it works

Basics lessons start with **Learn**: a short explanation, then a small program whose output you work out in your head. After that, every lesson and snippet has the same three stages:

1. **Copy**: type the code as shown. You need 95% accuracy to pass. A wrong key must be corrected before you move on, and counts once.
2. **Fill in**: type the missing parts. Any answer that passes the tests counts.
3. **From memory**: write the whole function. It comes back for review after 1, 3, 7, 14 and 30 days.

All but one of the systems lessons end with **Read real code**: you answer a question about a well-known open-source project, then compare. Download the source for it once with `python get_reading.py`. In a **bug hunt** you write down what is wrong before you can run anything.

If you pass **From memory** without looking, the earlier steps are ticked off too.

**Next up** opens a due review, then whatever you've started, then the basics. After that it mixes the topics.

**Typing** is a short daily session of five rounds. The first round of the day is a check without help, so you see what stuck. The other rounds work on the keys and key pairs you miss or hesitate on, inside real code.

The **finger guide** shows which finger to use, and which one holds Shift. By default it helps with keys you don't know yet, and after that only when you slip or pause. [LEARN.md](LEARN.md) explains why.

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
