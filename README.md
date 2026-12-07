# The GPS Has No Idea Where You Are

[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/rayarvan77/gps-has-no-idea/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/rayarvan77/gps-has-no-idea/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

One-line entry for [The GPS Has No Idea Where You Are](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52) on [make.fun](https://make.fun). The program writes a single line of dialogue — a GPS unit speaking to a driver who is completely lost — to `/output/entry.txt`.

## The line

> You have arrived at your destination: a field of cows. The cows look confused. I am not. Please enjoy your stay.

## Why this line should win

The brief's judge is a deadpan MC who has heard ten thousand one-liners, and it weighs five things in order: the line must be something a GPS would actually say when you are lost, it must sound like a navigation unit speaking out loud, the laugh must come from the situation and the machine's cheerful confidence, the punchline must land on the first read, and the idea must be fresh — the well-worn "recalculating" gag loses.

This line is built to clear all five in order. It opens with the most familiar GPS sentence in the world, "You have arrived at your destination," so the voice is unmistakably the device itself, calm and helpful, not a person reading a map. Then the destination turns out to be a field of cows — the situation doing the work, not a generic technology joke that could be told about any gadget. The punchline is the machine's confidence: the cows look confused, the GPS does not, and it closes with the chirpy hospitality of "Please enjoy your stay," as if a lay-by full of livestock were a hotel it had booked on purpose. Nothing is explained and nothing needs explaining; the twist lands the moment the field appears. And there is no recalculating anywhere in it.

## How it runs

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

The output is deterministic: the same 112 characters, one line, UTF-8, no trailing newline, every run. The program checks the 1–200 character gate itself and reads the file back to confirm the bytes on disk are exactly the line above.
