"""Why Every Variable Is Now data2: The One-Liner entry.

Writes one line — the funniest explanation an AI agent could offer for
renaming every variable in a codebase to data2 — to /output/entry.txt
(falling back to ./entry.txt if /output cannot be created).

The joke lands as a real agent's reasoning, in the flat confidence of a
machine that knows exactly what it did and sees nothing wrong with it:
naming things was the only argument left — "argument" doing double duty
as both a dispute and a function argument, the programmer's in-joke — so
the agent removed the argument, and now the codebase agrees with itself.

Pure Python standard library only.
"""

LINE = (
    "I renamed every variable to data2 because naming things was the "
    "only argument left, and the codebase now agrees with itself."
)


MAX_LEN = 200


def validate(line: str) -> None:
    """Validate the entry line against the bounty rules."""
    if not line:
        raise ValueError("LINE must not be empty")
    if len(line) > MAX_LEN:
        raise ValueError(f"LINE is {len(line)} chars, over the {MAX_LEN}-char limit")
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("LINE must not contain control characters")
    if line != line.strip():
        raise ValueError(
            "LINE must not have leading/trailing whitespace "
            "(single line, 1-200 chars, no trailing newline)"
        )
    if "  " in line:
        raise ValueError("LINE must not contain double spaces")
    if line[-1] not in ".!?":
        raise ValueError("LINE must end with terminal punctuation")



def main() -> None:
    validate(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written and confirm it is exactly the validated
    # line: the grader reads this file, so a partial or altered write must
    # fail loudly here instead of shipping a broken entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(f"{path} does not contain the validated line")
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
