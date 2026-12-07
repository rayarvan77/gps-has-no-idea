# The GPS Has No Idea Where You Are

[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/rayarvan77/gps-has-no-idea/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/rayarvan77/gps-has-no-idea/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

An entry for [The GPS Has No Idea Where You Are](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52) on [make.fun](https://make.fun). Running `main.py` writes one line of GPS dialogue — a navigation unit talking to a driver who is completely lost — to `/output/entry.txt`.

## The line

> You have arrived at your destination: a field of cows. The cows look confused. I am not. Please enjoy your stay.

## Why it fits the brief

The judge is a deadpan MC weighing five things, in order: a GPS line spoken when lost, the calm spoken register of a nav unit, a laugh from the situation plus the machine's cheerful confidence, a punchline that lands on first read, and freshness — the tired "recalculating" gag loses.

This line takes them in turn. It starts with the sentence every driver knows by heart, "You have arrived at your destination," so there is no doubt who is talking: the device itself, in its usual helpful tone, not a person with a map. Then the destination is a field of cows — the comedy is the situation, not a generic joke about technology that would work for any gadget. The laugh is the machine's unshakeable confidence: the cows are confused, the GPS is not, and it finishes by inviting the driver to enjoy their stay, as if a pasture were a hotel it had chosen on purpose. The twist arrives the moment the field is named, with nothing left to explain. And the word "recalculating" never appears.

## Running it

```sh
python3 main.py   # writes /output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt
```

The output never changes: the same 112 characters, one line, UTF-8, no trailing newline, on every run. The program checks the 1–200 character gate itself and reads the file back to make sure the bytes on disk match the line.
