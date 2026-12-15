import os

E = "I missed the deadline because I spent Tuesday planning how to finish it early, Wednesday recovering from how productive Tuesday felt, and Thursday actually reading the brief."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(E)
