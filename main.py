import os
from pathlib import Path


ENTRY = "Depict any subject against a pale, uncluttered field; add one tiny red square in the lower-right corner."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
