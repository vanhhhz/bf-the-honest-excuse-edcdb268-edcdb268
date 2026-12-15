import os

E = "I missed the deadline because I spent Tuesday planning how to finish it early, Wednesday recovering from how productive Tuesday felt, and Thursday actually reading the brief."

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(E)
