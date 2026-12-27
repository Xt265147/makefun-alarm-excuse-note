"""Excuse note from the alarm clock: five minutes accepted as legal tender."""
from pathlib import Path

line = "Dear teacher, he did hear me; he negotiated, I accepted five more minutes as legal tender, and we both overslept on the proceeds. — The Alarm Clock"
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
