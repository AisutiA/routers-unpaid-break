"""Write the one-line entry to the required text path."""

from pathlib import Path

line = "I don't crash at the worst moment — I wait until the movie reveals the killer, then take my one unpaid break."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line, encoding="utf-8")
