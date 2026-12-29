import os

ENTRY = "We didn't lock you out \u2014 we staged an intervention, because nobody who leaves at 7 a.m. in slippers should be trusted with a spare."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
