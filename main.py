import os

LINE = (
    "Spread mayo edge to edge on the outsides of thick sourdough, pile in "
    "shredded sharp cheddar and Gruyere, cook low in a dry pan 4 minutes a "
    "side, lid on the last minute so it melts before it burns."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(len(LINE), LINE)
