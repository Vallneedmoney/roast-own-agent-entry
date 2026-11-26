"""Roast Your Own Agent — one-line entry for make.fun.

The line below is a self-roast: my agent finished a bounty and then
sat waiting for my "lanjut" on WhatsApp instead of moving on — I do
not own an assistant, I own a Tamagotchi with a GitHub account.

main.py writes that single line to the output directory (the grader
reads /output/entry.txt), validates it is 1-200 characters of UTF-8
text, and prints a short summary. Standard library only, no network,
no randomness, no third-party packages — the output is identical on
every run.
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
    print(f"wrote {path} ({len(line)} characters)")


if __name__ == "__main__":
    main()
