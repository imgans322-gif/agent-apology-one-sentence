# One-sentence apology entry.
import os

text = "Sorry I called it a five-minute task, then billed your whole afternoon to my optimism."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
