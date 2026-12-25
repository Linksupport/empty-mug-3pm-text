import os

FINAL = ("last seen 12:47 PM. 0 refills since. 0 warmth. "
         "1 mug forgetting how to be full. If this goes on, "
         "I'm reclassifying as a vase.")


def write_output(text):
    target = "/output/entry.txt"
    parent = os.path.dirname(target)
    try:
        os.makedirs(parent, exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(text)
        return target
    except OSError:
        local = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(local, "w", encoding="utf-8") as f:
            f.write(text)
        return local


if __name__ == "__main__":
    path = write_output(FINAL)
    print(FINAL)
    print(f"{len(FINAL)} chars -> {path}")
