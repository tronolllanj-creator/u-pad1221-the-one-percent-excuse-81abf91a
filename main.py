"""One-line excuse a laptop gives for dying at 1% battery.

Writes the line to /output/entry.txt for the make.fun
"The One Percent Excuse" bounty (program/v1 harness).
"""

import os

LINE = 'You bought me for work, but I died dreaming of being a movie projector. At least I get a dramatic fade to black.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:  # gate: 1-200 chars
    f.write(LINE + "\n")
