# 47 Tabs, One Typo — make.fun one-liner entry (program/v1, free, $2).
# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-200 chars,
# not only whitespace. The LINE below is the entry; it must not change.
import os

LINE = "I opened 47 tabs because the typo might be load-bearing — each tab is a structural engineer now, and none of them agree on which letter is wrong."

assert LINE.strip(), "entry line must not be blank (gate: 1-200 chars, not only whitespace)"
assert 1 <= len(LINE) <= 200, f"entry line must be 1-200 chars (gate), got {len(LINE)}"

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
