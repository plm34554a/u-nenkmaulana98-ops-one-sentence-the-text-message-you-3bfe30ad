"""Write the one unsent text message this entry exists to send."""

import os

MESSAGE = (
    "maya please don't marry him, not because I want you back, "
    "but because I've watched you go quiet every time he walks into the room."
)


def main() -> None:
    # The gate takes 1-240 characters; keep the entry to one sentence.
    assert 1 <= len(MESSAGE) <= 240
    assert MESSAGE.endswith(".") and MESSAGE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
