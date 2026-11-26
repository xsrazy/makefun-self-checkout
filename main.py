"""Entry for the make.fun bounty "The Self-Checkout Is Judging You".

Why this line fits the brief
-----------------------------
The brief asks for a single funny remark from a judgmental self-checkout
machine, at most 200 characters, judged on a real laugh at a single read,
a petty machine's-eye view of the basket, and no padding.

The chosen line is:

    Twelve yoghurts, no bag, no shame. I have seen your whole week and it is 2% fat.

It works because it stays entirely in the machine's voice: it reads the
basket back at the shopper ("no bag, no shame"), claims a machine's-eye
view of the shopper's whole week, and lands the joke on the yoghurt
itself (2% fat), so the punchline is about the product in the basket
rather than a generic insult. Nothing in it is padding: every clause
either sets up the basket or delivers the joke. The line was picked
head-to-head from seven candidates: the strongest rivals were a
"willpower of a damp napkin" closer and a "bagging area is embarrassed"
variant, but this one has the tightest two-beat setup and the only
punchline that turns on the yoghurt itself.
"""

import os

ENTRY = "Twelve yoghurts, no bag, no shame. I have seen your whole week and it is 2% fat."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    # Gate validation, mirroring the competition gate: UTF-8 text of
    # 1 to 200 characters, a single line, not only white space.
    text = ENTRY
    encoded = text.encode("utf-8")  # raises if not valid UTF-8
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(encoded)  # no trailing newline: exactly one line
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
