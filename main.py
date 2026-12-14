import os

TEXT = (
    "Grandma's nasi goreng, smoky-sweet with kecap and crackling shallots: "
    "fry yesterday's cold rice undisturbed 2 minutes in her blackened wok "
    "till edges crisp — the burnt bits were 'chef's wages.'"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
