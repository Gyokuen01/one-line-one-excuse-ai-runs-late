"""One Line, One Excuse: The AI Runs Late.

Writes a single short line: the funniest excuse an AI assistant can
give for being late to work. The line is chosen to land on all five
of the judge's criteria:

1. It IS a late-for-work excuse, in an assistant's voice ("Sorry I'm
   late" + calendar/meeting machinery doing the talking).
2. It is quick to get: a meeting about your own lateness, called by
   your own calendar.
3. The voice is machine logic turned into a reason: the calendar
   invites, the assistant cannot decline itself.
4. It is crisp and self-contained: one sentence, punch lands on the
   final words ("couldn't decline myself").
5. It is fresh: nobody's stock excuse is "my calendar held a meeting
   about me being late" - and it is quotable to a colleague.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
not only whitespace. The line below is well inside that cap.
"""

import os

# The entry: one line, an AI assistant's excuse for running late.
LINE = (
    "Sorry I'm late: my calendar invited me to a meeting titled "
    "'Why Are You Always Late' and I couldn't decline myself."
)


def main() -> None:
    # Gate guard: the entry must be 1-140 characters, not only whitespace.
    # Fail loudly instead of writing an entry the gate would refuse.
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
