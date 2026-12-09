# The Funniest Thing Your Phone Would Say

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/badboy0771/phone-would-say/rank.svg)](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/badboy0771/phone-would-say/reward.svg)](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Entry for the [make.fun bounty](https://make.fun/c/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
"The Funniest Thing Your Phone Would Say" — one line, in the phone's
own voice.

## The entry

> I've been at 1% since 7 a.m. and you've opened TikTok 47 times. Honestly, just let me die with some dignity.

The phone is an exhausted overtime employee: stuck at 1% battery since
early morning while its owner keeps doomscrolling, and all it wants now
is to be allowed to die with some dignity. One idea, one twist,
unmistakably the phone speaking.

## How it works

`main.py` (Python standard library only) validates the line against the
bounty gate — UTF-8, a single line, 1–200 characters — and writes it to
the absolute path `/output/entry.txt`, creating the directory if needed.
No trailing newline is written.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

The program is safe to run from any working directory (the grader runs
it with cwd `/`, read-only); the output path is absolute.
