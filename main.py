import os

os.makedirs("/output", exist_ok=True)

entry = "Force-pushed Friday: my ex and my lead rewrote the same migration at 4:58, and the merge that stuck erased their branches and my weekend."

with open("/output/entry.txt", "w") as f:
    f.write(entry + "\n")
