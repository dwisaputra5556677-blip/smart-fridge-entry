import os
ENTRY = "Fourth visit since 2 AM. The leftover cake has filed a restraining order, and I support it."
def validate(entry):
    assert 1 <= len(entry) <= 180, "gate 1-180 chars"
    assert entry.strip(), "not blank"

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
