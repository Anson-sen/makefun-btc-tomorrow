"""make.fun entry: BTC Tomorrow - The Sharpest One-Line Call.

Writes one exact BTC/USD price call for tomorrow to entry.txt.
"""

import os

# The gate allows 1 to 160 characters; the call must stay inside it.
MAX_CHARS = 160

# The call (113 characters, inside the 160-character gate).
# Levels: $47,537 is the 24h low the bounce started from; $50,894 is the
# 24h high buyers must reclaim; $51,000 is the resistance the bounce
# carries through; $52,000 is the target above it.
CALL = (
    "BTC closes at $52,000 tomorrow as buyers reclaim $50,894 "
    "and the +3.3% bounce carries through $51,000 resistance."
)


def output_dir() -> str:
    """Pick the grader's output directory, with local fallbacks."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "./output"


def main() -> None:
    if not 1 <= len(CALL) <= MAX_CHARS:
        raise ValueError(
            f"call must be 1 to {MAX_CHARS} characters, got {len(CALL)}"
        )
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
