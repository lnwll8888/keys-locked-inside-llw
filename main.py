import os

SENTENCE = (
    "We didn't lock ourselves in on purpose — the spare key dared us, the cat held "
    "the door, and frankly these couch cushions beat being sat on in your jeans "
    "pocket all day."
)

def main():
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
