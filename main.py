# One-sentence excuse for a bus that drove right past the stop.
# Writes the line to /output/entry.txt (MAKEFUN_OUTPUT_DIR locally).
import os

line = (
    "My bus didn't skip my stop; it saw me sprinting with a coffee, a "
    "backpack, and main-character energy, then decided this route was not "
    "emotionally prepared for my boarding scene."
)
assert 1 <= len(line) <= 280 and "\n" not in line
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
