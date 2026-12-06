import os

TEXT = "It was just one command — the database had a backup, right? ...Right? I'm going to get coffee now. Forever."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
