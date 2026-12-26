import os

LINE = "Excuse note: I rang at 7:00, 7:09 and 7:18, he snoozed all three — I'm not his alarm clock anymore, I'm his accomplice."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
