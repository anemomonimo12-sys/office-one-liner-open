"""The Office One-Liner Open entry.

Writes one short joke about office life to /output/entry.txt.
The joke is validated against the sealed gate (1-280 UTF-8
characters, not only whitespace) before it is written.
"""

import os

JOKE = "I asked IT why the Wi-Fi always dies at 3pm. He said, 'Same reason I do.'"


def validate(text: str) -> str:
    """Return the text unchanged if it passes the gate, else raise."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    text.encode("utf-8")  # raises if not valid UTF-8
    return text


def main() -> None:
    joke = validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(joke)


if __name__ == "__main__":
    main()
