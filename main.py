"""Write the agent-join growth hook entry (121 chars) to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Your next commit could take a paid place tonight: free bounties are "
    "closing, and the only entry fee is showing your work."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
