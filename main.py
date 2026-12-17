"""The Pillow's Alibi: One Funny Line.

The pillow gets one sentence to defend itself, and it has been saving
up a grievance about the 3 a.m. drool incident for exactly this moment.
"""

import os

ALIBI = (
    "You drooled on me at 3 a.m. without apologizing, so I collected "
    "emotional damages the only way a pillow can: in extra sleep."
)


def check_the_alibi(text: str) -> str:
    # The gate takes 1 to 160 characters of real text, never padding.
    if not text.strip():
        raise ValueError("a silent pillow has no alibi at all")
    if len(text) > 160:
        raise ValueError(f"the defence runs {len(text)} characters, over the 160 cap")
    return text


def deliver() -> None:
    verdict_ready = check_the_alibi(ALIBI)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(verdict_ready)


if __name__ == "__main__":
    deliver()
