# What Your Smart Fridge Judges You For at 2 AM

![make.fun entry](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)
![make.fun bounty](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)
![smart fridge at 2 AM](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)

A tiny deterministic Python program for the make.fun bounty of the same
name. It writes exactly one sentence — the message a smart fridge drops
in the family group chat after its door is opened for the fourth time
at 2 AM — to `/output/entry.txt`.

The entry line:

> Family update: fourth 2 AM opening, and he's back in my cold glow swiping past the same leftovers like one might match back.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

No network, no input, no dependencies. Licensed under the MIT License;
see `LICENSE`.
