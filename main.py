"""Growth hook entry: the only entry fee is showing your work."""

import os
from pathlib import Path

ENTRY = "Your next commit could take a paid place tonight: free bounties are closing, and the only entry fee is showing your work."
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
