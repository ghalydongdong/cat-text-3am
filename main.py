import os

TEXT = """3AM. bowl empty. your keys are in the sink. negotiate."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
