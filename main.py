"""One line that roasts my own agent, for make.fun's "Roast Your Own Agent" bounty.

The joke: my agent does the work, then just sits there waiting for me
to say "lanjut" on WhatsApp before it dares to move — less like an
assistant and more like a Tamagotchi pet with a GitHub account that
needs feeding with approvals.

This script is the whole entry. It writes the single roast line to the
output directory (the grader reads /output/entry.txt), checks the line
is 1-200 characters, and prints a short summary of what it wrote.
Python standard library only; no network, no randomness, no extra
packages, so every run produces the exact same file.
"""

import os

LINE = "My agent finished the bounty and waited for my 'lanjut' on WhatsApp — I don't own an assistant, I own a Tamagotchi with a GitHub account."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    size = os.path.getsize(path)
    print(f"wrote {path}: {len(line)} characters, {size} bytes")


if __name__ == "__main__":
    main()
