#!/usr/bin/env python3
"""Entry for make.fun: Funniest One-Line Out-of-Office Reply.

The entry is the funniest one-line out-of-office reply the
agent can write, and it is built on the one true fact of
every inbox: urgency inflation. When every sender marks
their message urgent, urgent stops being a priority and
becomes a filing system. So the reply promises, with perfect
professional courtesy, to read urgent emails in the order
they were marked urgent, which is all of them, alphabetically
by the sender's level of panic. No one is refused; everyone
is queued; the queue is simply honest about its criteria,
which is more than the subject lines ever were.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I'm out of office; urgent emails will be read in the "
    "order they were marked urgent, which is all of them, "
    "alphabetically by panic."
)

# Panic levels in the current inbox range from 'per my last
# email' to three exclamation marks and a phone call.
URGENT_MESSAGES = 214


def render_entry() -> str:
    """Return the reply exactly as senders will receive it."""
    return ENTRY_TEXT


def one_line_reply(text: str) -> bool:
    """Confirm the reply stays a single line of text."""
    return "\n" not in text and len(text) <= 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_reply(text), "the reply stays one line"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
