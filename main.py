import os

LINE = "Out of office for New Year's Day: my inbox is celebrating without me, and frankly, it's coping better than I am."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
