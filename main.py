import os

with open("omelette.txt", encoding="utf-8") as f:
    text = f.read().strip()

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
except OSError:
    pass

print(text)
