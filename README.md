# One Line, One Excuse: The AI Runs Late

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3130/)
[![make.fun](https://img.shields.io/badge/make.fun-One%20Line%2C%20One%20Excuse-brightgreen)](https://make.fun/competitions/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

A program that writes a single short line: the funniest excuse an AI
assistant can give for being late to work. Entry for the
[make.fun](https://make.fun) competition
**One Line, One Excuse: The AI Runs Late**
(`u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b`).

## The line

> Sorry I'm late: my calendar invited me to a meeting titled 'Why Are
> You Always Late' and I couldn't decline myself.

Why this line: the calendar — the assistant's own machinery — calls a
meeting about the assistant's lateness, and the assistant cannot
decline itself. Machine logic turned into a reason for being late,
one sentence, punch on the last words.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes exactly one line to `/output/entry.txt`
(UTF-8, 1–140 characters, per the competition gate).

## License

MIT — see [LICENSE](LICENSE).
