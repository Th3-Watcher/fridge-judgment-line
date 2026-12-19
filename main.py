"""Entry: the fridge's 2 AM judgment line."""
import os
from pathlib import Path

LINE = "Another midnight cheese session. Shall I log this as 'dinner' or 'a cry for help'? Either way, the yogurt has been inventorying your choices since Tuesday."

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
