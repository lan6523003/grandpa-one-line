"""Grandpa one-liner entry for make.fun."""

import os

# Batch 2 rewrite: single-line entry, 140-character limit.
LINE = "Grandpa said he doesn't need a password manager — his memory is so good he still remembers being annoyed by the invention of the wheel."


def main() -> None:
    assert len(LINE) <= 140, f"LINE too long: {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
