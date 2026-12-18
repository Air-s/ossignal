# ds-kimi/keytremor

来源: https://github.com/ds-kimi/keytremor

---

Your MacBook can feel what you type: reads keystrokes from the built-in motion sensor (accelerometer + gyroscope). A browser game, the full evaluation, and defenses.

## README 摘录

# keytremor

[![test](https://github.com/ds-kimi/keytremor/actions/workflows/test.yml/badge.svg)](https://github.com/ds-kimi/keytremor/actions/workflows/test.yml)

keytremor reads what you type on a MacBook from the laptop's built-in motion sensor.

![keytremor reading keystrokes from a MacBook's motion sensor in real time](docs/media/demo.gif)

The red line is the motion sensor, live. Each spike is one keystroke, and the tag above it is the letter the model read from that spike's 130 ms of vibration. The clip replays a real typing session the model never trained on. It read the Declaration of Independence back as *"that they are endowed by their creator with"*.

Apple Silicon MacBooks have an accelerometer and a gyroscope inside. On macOS 26 and macOS 27 any app can read them 800 times a second, with no permission prompt and no indicator. Every keystroke shakes the laptop a tiny bit, and each key shakes it a little differently because it sits at a different spot on the chassis. I trained a small neural network on those vibrations. It needs no microphone, no camera and no keylogger.

On typing sessions it never saw, it recovers 87.9% of the characters when it knows *when* each key went down. An app can get that timing with no permission either: macOS's `HIDIdleTime` counter, the trick [BRUTUS](https://arxiv.org/abs/2609.21569) uses, caught 99.7% of key presses within 3 ms of the keyboard ([details below](#what-these-numbers-assume)). Its first guess is the right key 68% of the time. With 31 keys, guessing blindly gets 3%.

**Update, 2026-12-15:** on the same recordings, with no new data, a better language model and a test-time adaptation step raise this from 87.9% to 91.5% of characters, and the first guess from 68% to 70%. The 87.9% figure is the one published at release and stays below for reference. [What changed](#update-2026-12-15-same-data-better-decoding).

**Update, 2026-12-16:** a larger word list for the language model, still from public-domain books and never from the typing prompts, takes this to 93.0% of characters and 81.8% of whole words. The first guess does not change. [Details](#update-2026-12-16-a-larger-word-list).

**About "trained on your own typing":** this is a proof of concept, one person on one laptop. Today the model learns from a few minutes of the target's own typing, because I only had my own typing to train on. That is a limit of this demo, not a protection. Much of the signal comes from where each key sits on the chassis, and that is the same on every MacBook of a given model, whoever types. Someone with more data could record many people, typing styles and machines of the same model, and train one general model that reads a new person with no training on them at all. I have not built or measured that model. It is the obvious next step for anyone with the resources, so do not count on the per-person training as a defense. More in [Limits](#limits).

The attack is not mine. [BRUTUS](https://arxiv.org/abs/2609.21569) described it first, without code. I wanted to know how bad it really is on my own laptop, and whether it can be detected or jammed, so this repo has the attack, the full evaluation and a few defenses.

## Try it

You need an Apple Silicon MacBook, Python 3.11+ and the Xcode command line tools (`xcode-select --install`). I tested on a MacBook Air M5 with macOS 26.6.2, and rechecked on macOS 27.3 (build 26C62) on 2026-12-15: both sensors still stream at 800 Hz and `HIDIdleTime` is still readable, with no permission prompt. M1 to M4 are untested, so please report what you get. Apple's `/usr/bin/python3` is 3.9: if `make` complains, `brew install python@3.12` and use `make PY=python3.12 venv helpers`.

```bash
git clone https://github.com/ds-kimi/keytremor && cd keytremor
make venv helpers
.venv/bin/keytremor play
```

Your browser opens a small game with three steps.

1. You teach it. Type the sentences on screen, mistakes and all. 3 minutes unlocks the game, but I recommend 15, because the model improves a lot with more of your typing. (The full evaluation used about 1,200 keystrokes per session, over 7 sessions.)
2. It trains, which takes about 10 seconds on the Mac's GPU.
3. You play. Type anything. Your keys appear on top and the sensor's guesses below, in white when right and red when wrong. The big number is how much of your typing it is reading.

After a short teaching round you will score lower than the numbers on this page, which come from about 30 minutes of recorded typing. "Teach it more" adds another round, and every round you type is kept and used.

![The game: what you typed on top, what the motion sensor read below, the score on the right](docs/media/hero.png)

Everything runs on your Mac and nothing is uploaded. Your recordings stay in `data/`, which is gitignored (see [Privacy](#privacy)). The game needs no permission at all, because it gets key timing from the browser page. By default it uses your keyboard only to know *when* a key went down, so the
