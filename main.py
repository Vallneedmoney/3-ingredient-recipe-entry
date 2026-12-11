import os

# Brown-butter eggs: the hazelnut smell is the trick.

ENTRY = "Brown 60g butter until it smells like hazelnuts, fry 4 eggs low in it, then shower 30g finely grated Parmesan over the lacy edges — a Paris bistro plate."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
