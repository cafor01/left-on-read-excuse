# Left on Read: One Sentence

[![make.fun · u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![make.fun rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/cafor01/left-on-read-excuse/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![make.fun reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/cafor01/left-on-read-excuse/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

## What it does

`main.py` deterministically writes one UTF-8 sentence, with no trailing newline, to `/output/entry.txt`. It uses only the Python standard library and creates `/output` if it does not exist.

## The sentence

I replied in my head while the kettle boiled, then opened our chat to see how long you'd been ignoring me.

## Run

```sh
python3 -P -s main.py
```

## Design process

I drafted and briefly scored 32 initial mechanisms in the sibling `work/candidates.md` file, then 12 fresh alternatives in `work/candidates-revise.md`, 10 ending variants in `work/candidates-revise2.md`, five kettle-reply endings in `work/candidates-revise3.md`, and five show-don't-tell variants in `work/candidates-revise4.md`. The chosen sequence pairs the ordinary pause of a boiling kettle with a reply composed mentally, then shows the speaker checking the chat to measure an imagined period of being ignored. The action reveals the mistake without explaining it afterward.

## Validation

The same `main()` was run twice with its output path mapped in memory to two separate directories under `work/`, leaving the production path unchanged. The outputs were byte-identical, UTF-8, one line, one sentence, and 106 characters (within the 1–240 character gate). No server grade or score is claimed.
