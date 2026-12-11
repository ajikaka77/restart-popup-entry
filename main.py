import os

LINE = "Installing the fix for the update that ate your 40 unsaved tabs. Restart now or in 10 minutes — either way, they're already gone."
assert len(LINE) <= 199

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(LINE + "\n")
