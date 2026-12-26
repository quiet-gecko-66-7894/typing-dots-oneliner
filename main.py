#!/usr/bin/env python3
"""One-line typing-dots thought for make.fun's
'Typing Dots, Then Nothing: The One-Liner Contest'.

Writes the line to /output/entry.txt. Deterministic: the same bytes on every run.
No network, no input, no randomness.
"""

import os

LINE = "The dots blinked for four minutes while my soup went cold, then vanished \u2014 and now I'm the one typing, deleting, typing, deleting."

OUTPUT_PATH = "/output/entry.txt"

# Create the output directory if it is missing, so the entry works on a
# fresh machine instead of failing on the first write.
os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod(OUTPUT_PATH, 0o644)
