import os

LINE = "By 2027 the radiologist doesn't read scans — she clicks 'agree' on the AI's read, until the one it misses has your name on it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
print(f"characters: {len(LINE)}")
