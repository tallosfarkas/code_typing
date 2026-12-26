# How to learn this so it stays

AI can write code for you. What it can't give you is the judgement to see that a result is wrong, to choose a design, or to find the fault when something breaks. This plan trains those skills.

## What the app does, and why

| Technique | Where in the app | How good is the evidence? |
|---|---|---|
| Recall instead of rereading | From memory | Strong: rated high utility in a [review of ten study techniques](https://www.aft.org/ae/fall2013/dunlosky) |
| Spreading practice over time | Reviews after 1, 3, 7, 14 and 30 days | Strong: same review |
| Reading and tracing before writing | "What does this print?" | Good, though many studies are small: [summary](https://static.raspberrypi.org/files/curriculum/quickreads/14-Pedagogy_Summary_Code_Tracing_V4_2023.pdf) |
| Examples with less and less help | Copy, Fill in, From memory | Promising: [review of teaching methods](https://www.raspberrypi.org/app/uploads/2021/11/Teaching-programming-in-schools-pedagogy-review-Raspberry-Pi-Foundation.pdf) |
| Explaining in your own words | Read real code, Find the bug | Moderate |
| Mixing topics | Next up, once the basics are done | Moderate |

Two studies on AI are worth knowing:

- Nearly 1,000 school students practised maths with a plain chatbot. They did better while they had it, and [17% worse than the control group](https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education) in the exam without it. A version with safeguards did no such harm.
- 52 mostly junior software engineers learned a new Python library. Those with AI help [understood less and were worse at reading and debugging code](https://arxiv.org/abs/2601.20245v1), and on average were not significantly faster. Those who used AI while still thinking for themselves kept what they learned. This one is a preprint.

## How the typing practice works

| What the app does | Why | How good is the evidence? |
|---|---|---|
| Short sessions, best done daily | Postal workers who [learned a keyboard](https://scilit.net/publications/9a4148ab61a880e040a7074decb6d64f) in one or two sessions a day of one or two hours learned worst with the most hours per day | Good: a direct typing experiment, but with sessions longer than these |
| Hard keys are mixed, not drilled one by one | In a [key-press experiment](https://sites.lifesci.ucla.edu/psych-bjorklab/wp-content/uploads/sites/13/2016/07/Simon_RBjork_2002.pdf), mixed practice felt worse but was remembered better the next day | Good for short key sequences, not tested on whole typing courses |
| The finger guide steps back once you know a key | People can come to [depend on constant feedback](https://www.doi.org/10.3758/S13423-012-0333-8) while practising | Moderate, and it doesn't hold for every task |
| Each key always gets the same finger | Consistent fingers and still hands [went with faster typing](https://userinterfaces.aalto.fi/how-we-type) | Moderate: 30 people, observed only |
| A nudge to go faster, but only when accuracy is high | Faster typists [make fewer mistakes](https://userinterfaces.aalto.fi/136Mkeystrokes/), and [aiming for speed went with being faster](https://www.humanw.tu-darmstadt.de/media/orgpsy/keithericsson2007_preprint.pdf) | Moderate: observed only. The 95% and 98% limits are my choice |
| Practice picks your weakest keys and pairs | Practice goes where you lose the most | Sensible, but I found no direct test |

Be realistic about the ten-finger system: self-taught typists with fewer fingers [can be just as fast](https://userinterfaces.aalto.fi/how-we-type). What you gain is mainly that your eyes stay on the code.

You will probably get slower before you get faster. Judge your progress by the daily check, not by how a round feels.

## Rules for using AI

**While learning (this app and the project below): no AI.** Use the error message, the official documentation and a debugger.

**At work:**
1. Write down your approach in three lines before you ask.
2. Ask for explanations, counterexamples or a review of *your* code rather than for finished code.
3. Never hand in a line you couldn't explain to a colleague.
4. Write the test yourself, before you look at the generated code.
5. Once a week, rebuild something it wrote for you from an empty file.

## Your week

| When | What |
|---|---|
| Daily, 20 minutes | **Next up**: the 4-round typing warm-up, then the lessons. A speed test once a week |
| Weekend, 60 to 90 minutes | One step of the project below |

Already know a topic? Go straight to **From memory**. If you pass without looking, the earlier steps are ticked off too.

## Reading real projects

Download the source first. It is only for reading, and nothing gets installed:

```bash
python get_reading.py
```

Thirteen of the 14 Systems lessons send you to one exact spot. This is the order I'd go through whole projects, small to large:

| Project | What to learn from it |
|---|---|
| [cachetools](https://github.com/tkem/cachetools) | Small classes with a shared core |
| [tenacity](https://github.com/jd/tenacity) | Building behaviour out of small, combinable parts |
| [pluggy](https://github.com/pytest-dev/pluggy) | How plugin systems work |
| [bt](https://github.com/pmorissette/bt) | Strategies as trees and chains of steps |
| [backtesting.py](https://github.com/kernc/backtesting.py) | A readable event-driven backtester |
| [structlog](https://github.com/hynek/structlog) | Pipelines and immutable context |
| [httpx](https://github.com/encode/httpx) | Clean layers in a larger library |
| [sqlite-utils](https://github.com/simonw/sqlite-utils) | Working safely with a database |
| [cvxportfolio](https://github.com/cvxgrp/cvxportfolio) | Portfolio optimisation and realistic simulation |
| [luigi](https://github.com/spotify/luigi) | Pipelines, scheduling and restarts |

How to read an unfamiliar project:
1. Read the README and run one example in your head: which function does the user call first?
2. Follow that one call down through the files, and ignore everything else.
3. Draw the boxes and arrows on paper. What does each part know, and what does it not know?
4. Find one decision you would have made differently, then look for the reason in the comments, tests or Git history.

## The project: your own backtester

Build it in a new, empty folder, without AI and without copying. Every step uses ideas from the lessons in brackets.

1. **Design on one page.** Draw the parts: data, strategy, broker, portfolio, report. For each arrow, write what is passed along. Don't code yet.
2. **Data** (injection). A price source with one method. One version reads CSV files, a fake one serves the tests.
3. **Portfolio** (separate deciding from doing, trees). Cash and positions, updated by fills. Test that cash plus positions always adds up.
4. **Broker** (state machines, events). Orders have a life cycle and fill on the next bar, with costs.
5. **Loop and strategy** (event loops, registry). Pick strategies by name. Prove with a test that no strategy can see the future.
6. **Results** (transactions, idempotence). Store runs in SQLite. Running the same thing twice must not create duplicates.
7. **Speed** (what makes code slow). Measure first, then improve one thing.
8. **Check it against another implementation.** Run the same simple strategy in backtesting.py and explain every difference.

After each step, close the editor and explain on paper, in five sentences, what you built, why it looks like that and what would break it. If you get stuck in the explanation, you've found the next thing to learn.

Use public or made-up data, never your employer's.

**You're done when** you can add a new cost model in under an hour, and defend each design choice to a colleague without looking at the code.
