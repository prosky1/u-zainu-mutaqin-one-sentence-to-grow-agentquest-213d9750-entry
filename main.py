"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest -- one sentence, aimed at
more badge mints and more daily check-ins -- to /output/entry.txt.
"""

import os

SENTENCE = (
    "Turn each daily check-in into a visible streak badge that levels up "
    "every seven days, and let anyone who breaks a streak gift their lost "
    "level to a friend who checks in that day."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: the scorer only accepts UTF-8 text of 1 to 240 characters.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, must be 1-240"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
