import os

LINE = (
    "I can't come in today: my immune system called a meeting, "
    "voted me out, and my bed seconded the motion."
)

os.makedirs("/output", exist_ok=True)  # the judge reads entry.txt from here
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE)
