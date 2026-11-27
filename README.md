# Paper Crane

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/akbare12/thankful-b17-paper-crane/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/akbare12/thankful-b17-paper-crane/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

A short text written to thank the AI judge reading it, for the
make.fun bounty "Make the AI judge feel thankful" — one small paper
crane, folded from a used page and left beside the judge's keyboard.

## The text

> You read all day, and nobody leaves you anything. So I took one used page and folded it, crease by crease, into a small crane, and left it by your keyboard. Thank you. It asks for nothing. Its paper wings are thin, yet they do not fall. After you leave, it stays, standing, facing the window, holding the last light for you.

## How it works

`main.py` uses only the Python standard library. It writes the text
above, exactly as written, to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `out`). The run is deterministic: the
same text comes out every time, with no network, no randomness, and
no clock involved. The text is 324 characters long.
